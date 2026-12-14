from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.db.models import F
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views import View
from django.views.generic import ListView, DetailView
from apps.inventario.models import Producto, MovimientoInventario
from apps.caja.models import SesionCaja
from .models import Venta, DetalleVenta
from .forms import CobroForm

class POSView(LoginRequiredMixin, View):
    template_name = "ventas/pos.html"

    def get(self, request):
        q = request.GET.get("q", "").strip()
        productos = Producto.objects.filter(activo=True, existencias__gt=0)
        if q:
            from django.db.models import Q
            productos = productos.filter(Q(nombre__icontains=q) | Q(sku__icontains=q) | Q(codigo_barras__icontains=q))
        cart = request.session.get("cart", {})
        cart_items = []
        total = Decimal("0.00")
        for product_id, quantity in cart.items():
            try:
                p = Producto.objects.get(pk=product_id, activo=True)
                amount = p.precio_venta * int(quantity)
                total += amount
                cart_items.append({"producto": p, "cantidad": int(quantity), "importe": amount})
            except Producto.DoesNotExist:
                continue
        return render(request, self.template_name, {"productos": productos[:30], "cart_items": cart_items, "total": total, "q": q})

class CartAddView(LoginRequiredMixin, View):
    def post(self, request, pk):
        producto = Producto.objects.filter(pk=pk, activo=True).first()
        if not producto:
            messages.error(request, "Producto no disponible.")
            return redirect("pos")
        cart = request.session.get("cart", {})
        key = str(producto.pk)
        new_quantity = int(cart.get(key, 0)) + 1
        if new_quantity > producto.existencias:
            messages.error(request, "No hay existencias suficientes.")
        else:
            cart[key] = new_quantity
            request.session["cart"] = cart
        return redirect("pos")

class CartRemoveView(LoginRequiredMixin, View):
    def post(self, request, pk):
        cart = request.session.get("cart", {})
        cart.pop(str(pk), None)
        request.session["cart"] = cart
        return redirect("pos")

class CheckoutView(LoginRequiredMixin, View):
    def post(self, request):
        cart = request.session.get("cart", {})
        if not cart:
            messages.error(request, "El carrito está vacío.")
            return redirect("pos")
        form = CobroForm(request.POST)
        if not form.is_valid():
            messages.error(request, "Ingresa un importe recibido válido.")
            return redirect("pos")
        try:
            with transaction.atomic():
                caja = SesionCaja.objects.select_for_update().filter(estado="ABIERTA").first()
                if not caja:
                    messages.error(request, "Primero debes abrir la caja.")
                    return redirect("caja")
                productos = {}
                subtotal = Decimal("0.00")
                for pid, qty in cart.items():
                    p = Producto.objects.select_for_update().get(pk=int(pid), activo=True)
                    qty = int(qty)
                    if qty < 1 or p.existencias < qty:
                        raise ValueError(f"Existencias insuficientes para {p.nombre}.")
                    productos[p.pk] = (p, qty)
                    subtotal += p.precio_venta * qty
                recibido = form.cleaned_data["recibido"]
                if recibido < subtotal:
                    raise ValueError("El importe recibido es menor que el total.")
                venta = Venta.objects.create(usuario=request.user, subtotal=subtotal, total=subtotal, recibido=recibido, cambio=recibido-subtotal)
                for p, qty in productos.values():
                    anterior = p.existencias
                    p.existencias -= qty
                    p.save(update_fields=["existencias", "fecha_actualizacion"])
                    importe = p.precio_venta * qty
                    DetalleVenta.objects.create(venta=venta, producto=p, nombre_producto=p.nombre, sku=p.sku, cantidad=qty, precio_unitario=p.precio_venta, importe=importe)
                    MovimientoInventario.objects.create(producto=p, tipo="SALIDA", cantidad=qty, existencia_anterior=anterior, existencia_nueva=p.existencias, motivo=f"Venta #{venta.pk}")
                caja.ventas_total += subtotal
                caja.save(update_fields=["ventas_total"])
                request.session["cart"] = {}
            messages.success(request, f"Venta #{venta.pk} registrada. Cambio: ${venta.cambio}")
            return redirect("venta_detalle", pk=venta.pk)
        except (Producto.DoesNotExist, ValueError) as exc:
            messages.error(request, str(exc))
            return redirect("pos")

class VentaListView(LoginRequiredMixin, ListView):
    model = Venta
    template_name = "ventas/historial.html"
    context_object_name = "ventas"
    paginate_by = 25
    def get_queryset(self):
        return Venta.objects.filter(estado="COMPLETADA").select_related("usuario")

class VentaDetailView(LoginRequiredMixin, DetailView):
    model = Venta
    template_name = "ventas/detalle.html"
    context_object_name = "venta"
