from decimal import Decimal
from django import forms

class AperturaCajaForm(forms.Form):
    efectivo_inicial = forms.DecimalField(max_digits=12, decimal_places=2, min_value=Decimal("0.00"))

class CierreCajaForm(forms.Form):
    efectivo_contado = forms.DecimalField(max_digits=12, decimal_places=2, min_value=Decimal("0.00"))
