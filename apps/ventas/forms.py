from decimal import Decimal
from django import forms

class CobroForm(forms.Form):
    recibido = forms.DecimalField(max_digits=12, decimal_places=2, min_value=Decimal("0.01"))
