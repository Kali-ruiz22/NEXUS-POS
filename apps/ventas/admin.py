from django.contrib import admin
from .models import Venta, DetalleVenta

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 0
    readonly_fields = ("producto", "nombre_producto", "sku", "cantidad", "precio_unitario", "importe")

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ("id", "fecha", "usuario", "total", "estado")
    list_filter = ("estado", "fecha")
    inlines = [DetalleVentaInline]
    readonly_fields = ("usuario", "fecha", "subtotal", "total", "recibido", "cambio", "estado")
