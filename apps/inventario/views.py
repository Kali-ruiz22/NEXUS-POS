from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .forms import CategoriaForm, ProductoForm
from .models import Categoria, Producto, MovimientoInventario

class ProductoListView(LoginRequiredMixin, ListView):
    model = Producto
    template_name = "inventario/productos.html"
    context_object_name = "productos"
    paginate_by = 20

    def get_queryset(self):
        qs = Producto.objects.select_related("categoria").all()
        q = self.request.GET.get("q", "").strip()
        if q:
            from django.db.models import Q
            qs = qs.filter(Q(nombre__icontains=q) | Q(sku__icontains=q) | Q(codigo_barras__icontains=q))
        return qs

class ProductoCreateView(LoginRequiredMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = "form.html"
    success_url = reverse_lazy("productos")
    extra_context = {"page_title": "Nuevo producto"}

class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = "form.html"
    success_url = reverse_lazy("productos")
    extra_context = {"page_title": "Editar producto"}

class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = "confirm_delete.html"
    success_url = reverse_lazy("productos")

class CategoriaListView(LoginRequiredMixin, ListView):
    model = Categoria
    template_name = "inventario/categorias.html"
    context_object_name = "categorias"

class CategoriaCreateView(LoginRequiredMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = "form.html"
    success_url = reverse_lazy("categorias")
    extra_context = {"page_title": "Nueva categoría"}

class CategoriaUpdateView(LoginRequiredMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = "form.html"
    success_url = reverse_lazy("categorias")
    extra_context = {"page_title": "Editar categoría"}

class CategoriaDeleteView(LoginRequiredMixin, DeleteView):
    model = Categoria
    template_name = "confirm_delete.html"
    success_url = reverse_lazy("categorias")

class StockEntryView(LoginRequiredMixin, CreateView):
    template_name = "inventario/entrada.html"
    form_class = None

    def get(self, request, *args, **kwargs):
        from .forms import StockEntryForm
        self.form = StockEntryForm()
        return self.render_to_response({"form": self.form, "page_title": "Registrar entrada"})

    def post(self, request, *args, **kwargs):
        from .forms import StockEntryForm
        form = StockEntryForm(request.POST)
        if form.is_valid():
            producto = form.cleaned_data["producto"]
            cantidad = form.cleaned_data["cantidad"]
            motivo = form.cleaned_data["motivo"]
            with transaction.atomic():
                producto = Producto.objects.select_for_update().get(pk=producto.pk)
                anterior = producto.existencias
                producto.existencias += cantidad
                producto.save(update_fields=["existencias", "fecha_actualizacion"])
                MovimientoInventario.objects.create(producto=producto, tipo="ENTRADA", cantidad=cantidad, existencia_anterior=anterior, existencia_nueva=producto.existencias, motivo=motivo)
            messages.success(request, "Entrada de inventario registrada.")
            return redirect("productos")
        return self.render_to_response({"form": form, "page_title": "Registrar entrada"})
