from django.contrib import admin
from .models import Categoria, Producto, MovimientoInventario

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "activa", "fecha_creacion")
    search_fields = ("nombre",)
    list_filter = ("activa",)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("sku", "nombre", "categoria", "precio_venta", "existencias", "stock_minimo", "activo")
    search_fields = ("sku", "nombre", "codigo_barras")
    list_filter = ("categoria", "activo")

@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):
    list_display = ("producto", "tipo", "cantidad", "existencia_anterior", "existencia_nueva", "fecha")
    readonly_fields = ("producto", "tipo", "cantidad", "existencia_anterior", "existencia_nueva", "motivo", "fecha")
