from django.contrib import admin
from django.urls import include, path
from apps.usuarios.views import DashboardView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", DashboardView.as_view(), name="dashboard"),
    path("inventario/", include("apps.inventario.urls")),
    path("ventas/", include("apps.ventas.urls")),
    path("caja/", include("apps.caja.urls")),
    path("reportes/", include("apps.reportes.urls")),
]
