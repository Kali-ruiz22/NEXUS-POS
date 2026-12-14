from django.contrib import admin
from .models import SesionCaja

@admin.register(SesionCaja)
class SesionCajaAdmin(admin.ModelAdmin):
    list_display = ("id", "fecha_apertura", "fecha_cierre", "efectivo_inicial", "ventas_total", "diferencia", "estado")
    readonly_fields = ("usuario_apertura", "usuario_cierre", "fecha_apertura", "fecha_cierre", "efectivo_inicial", "ventas_total", "efectivo_esperado", "efectivo_contado", "diferencia", "estado")
