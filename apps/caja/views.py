from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views import View
from .models import SesionCaja
from .forms import AperturaCajaForm, CierreCajaForm

class CajaView(LoginRequiredMixin, View):
    template_name = "caja/caja.html"
    def get(self, request):
        caja = SesionCaja.objects.filter(estado="ABIERTA").first()
        historial = SesionCaja.objects.filter(estado="CERRADA")[:10]
        return render(request, self.template_name, {"caja": caja, "historial": historial, "apertura_form": AperturaCajaForm(), "cierre_form": CierreCajaForm()})

    def post(self, request):
        action = request.POST.get("action")
        if action == "abrir":
            form = AperturaCajaForm(request.POST)
            if form.is_valid():
                with transaction.atomic():
                    if SesionCaja.objects.select_for_update().filter(estado="ABIERTA").exists():
                        messages.error(request, "Ya existe una caja abierta.")
                    else:
                        SesionCaja.objects.create(usuario_apertura=request.user, efectivo_inicial=form.cleaned_data["efectivo_inicial"])
                        messages.success(request, "Caja abierta correctamente.")
            else:
                messages.error(request, "Revisa el importe inicial.")
        elif action == "cerrar":
            form = CierreCajaForm(request.POST)
            caja = SesionCaja.objects.filter(estado="ABIERTA").first()
            if not caja:
                messages.error(request, "No hay una caja abierta.")
            elif form.is_valid():
                with transaction.atomic():
                    caja = SesionCaja.objects.select_for_update().get(pk=caja.pk, estado="ABIERTA")
                    contado = form.cleaned_data["efectivo_contado"]
                    esperado = caja.efectivo_inicial + caja.ventas_total
                    caja.efectivo_esperado = esperado
                    caja.efectivo_contado = contado
                    caja.diferencia = contado - esperado
                    caja.usuario_cierre = request.user
                    caja.fecha_cierre = timezone.now()
                    caja.estado = "CERRADA"
                    caja.save()
                    messages.success(request, "Cierre de caja registrado.")
            else:
                messages.error(request, "Revisa el efectivo contado.")
        return redirect("caja")
