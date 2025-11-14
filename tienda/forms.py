from django import forms
from .models import Categoria, Producto

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion"]


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        # Incluimos el campo modelo
        fields = ["nombre", "modelo", "descripcion", "precio", "stock", "categoria", "imagen_url"]
