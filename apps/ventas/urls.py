from django.urls import path
from .views import POSView, CartAddView, CartRemoveView, CheckoutView, VentaListView, VentaDetailView

urlpatterns = [
    path("pos/", POSView.as_view(), name="pos"),
    path("carrito/agregar/<int:pk>/", CartAddView.as_view(), name="cart_add"),
    path("carrito/quitar/<int:pk>/", CartRemoveView.as_view(), name="cart_remove"),
    path("cobrar/", CheckoutView.as_view(), name="checkout"),
    path("historial/", VentaListView.as_view(), name="ventas_historial"),
    path("<int:pk>/", VentaDetailView.as_view(), name="venta_detalle"),
]
