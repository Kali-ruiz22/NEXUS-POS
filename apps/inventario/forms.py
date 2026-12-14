from django import forms
from .models import Categoria, Producto

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion", "activa"]
        widgets = {"descripcion": forms.Textarea(attrs={"rows": 3})}

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ["categoria", "sku", "codigo_barras", "nombre", "descripcion", "precio_compra", "precio_venta", "existencias", "stock_minimo", "activo"]
        widgets = {"descripcion": forms.Textarea(attrs={"rows": 3})}

class StockEntryForm(forms.Form):
    producto = forms.ModelChoiceField(queryset=Producto.objects.filter(activo=True))
    cantidad = forms.IntegerField(min_value=1)
    motivo = forms.CharField(max_length=200, required=False)
