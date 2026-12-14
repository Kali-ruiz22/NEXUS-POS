from django.urls import path
from .views import (
    ProductoListView, ProductoCreateView, ProductoUpdateView, ProductoDeleteView,
    CategoriaListView, CategoriaCreateView, CategoriaUpdateView, CategoriaDeleteView,
    StockEntryView,
)

urlpatterns = [
    path("", ProductoListView.as_view(), name="productos"),
    path("nuevo/", ProductoCreateView.as_view(), name="producto_nuevo"),
    path("<int:pk>/editar/", ProductoUpdateView.as_view(), name="producto_editar"),
    path("<int:pk>/eliminar/", ProductoDeleteView.as_view(), name="producto_eliminar"),
    path("categorias/", CategoriaListView.as_view(), name="categorias"),
    path("categorias/nueva/", CategoriaCreateView.as_view(), name="categoria_nueva"),
    path("categorias/<int:pk>/editar/", CategoriaUpdateView.as_view(), name="categoria_editar"),
    path("categorias/<int:pk>/eliminar/", CategoriaDeleteView.as_view(), name="categoria_eliminar"),
    path("entrada/", StockEntryView.as_view(), name="stock_entrada"),
]
