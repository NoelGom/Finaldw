from django.shortcuts import render, get_object_or_404, redirect
from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm

def inicio(request):
    return render(request, "tienda/inicio.html")

def creditos(request):
    return render(request, "tienda/creditos.html")

def categoria_list(request):
    categorias = Categoria.objects.all()
    return render(request, "tienda/categoria_list.html", {"categorias": categorias})

def categoria_create(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("categoria_list")
    else:
        form = CategoriaForm()
    return render(request, "tienda/categoria_form.html", {"form": form})

def categoria_update(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect("categoria_list")
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, "tienda/categoria_form.html", {"form": form})

def producto_list(request):
    productos = Producto.objects.select_related("categoria").all()
    return render(request, "tienda/producto_list.html", {"productos": productos})

def producto_create(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("producto_list")
    else:
        form = ProductoForm()
    return render(request, "tienda/producto_form.html", {"form": form})

def producto_update(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == "POST":
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect("producto_list")
    else:
        form = ProductoForm(instance=producto)
    return render(request, "tienda/producto_form.html", {"form": form})
