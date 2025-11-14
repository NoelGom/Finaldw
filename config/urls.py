from django.contrib import admin
from django.urls import path
from tienda import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.inicio, name="inicio"),
    path("productos/", views.producto_list, name="producto_list"),
    path("productos/nuevo/", views.producto_create, name="producto_create"),
    path("productos/<int:pk>/editar/", views.producto_update, name="producto_update"),

    path("categorias/", views.categoria_list, name="categoria_list"),
    path("categorias/nueva/", views.categoria_create, name="categoria_create"),
    path("categorias/<int:pk>/editar/", views.categoria_update, name="categoria_update"),

    
    path("creditos/", views.creditos, name="creditos"),
]
