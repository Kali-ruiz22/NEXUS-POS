from django.urls import path
from .views import CajaView
urlpatterns = [path("", CajaView.as_view(), name="caja")]
