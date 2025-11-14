from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    modelo = models.CharField(max_length=150, blank=True)  # NUEVO CAMPO
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name="productos")
    imagen_url = models.URLField(blank=True)

    def __str__(self):
        # Ej: "Honda HRV 2010"
        if self.modelo:
            return f"{self.nombre} {self.modelo}"
        return self.nombre
