from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Count
from django.utils import timezone
from django.views.generic import TemplateView
from apps.ventas.models import Venta
from apps.caja.models import SesionCaja

class ReportesView(LoginRequiredMixin, TemplateView):
    template_name = "reportes/reportes.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        today = timezone.localdate()
        month_start = today.replace(day=1)
        completed = Venta.objects.filter(estado="COMPLETADA")
        context["daily_sales"] = completed.filter(fecha__date=today).aggregate(total=Sum("total"), count=Count("id"))
        context["monthly_sales"] = completed.filter(fecha__date__gte=month_start).aggregate(total=Sum("total"), count=Count("id"))
        context["closings"] = SesionCaja.objects.filter(estado="CERRADA")[:30]
        return context
