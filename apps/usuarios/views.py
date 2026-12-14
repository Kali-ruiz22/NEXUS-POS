from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Count
from django.utils import timezone
from django.views.generic import TemplateView
from django.db.models import F as models_f
from apps.ventas.models import Venta
from apps.inventario.models import Producto

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        today = timezone.localdate()
        sales = Venta.objects.filter(fecha__date=today, estado="COMPLETADA")
        context["today_total"] = sales.aggregate(total=Sum("total"))["total"] or 0
        context["today_count"] = sales.count()
        context["low_stock"] = Producto.objects.filter(activo=True, existencias__lte=models_f("stock_minimo")).count()
        context["recent_sales"] = Venta.objects.filter(estado="COMPLETADA").order_by("-fecha")[:6]
        return context
