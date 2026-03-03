from django.db import models

# Create your models here.
class Producto(models.Model):

    CATEGORIAS = [
        ('bebida', 'Bebida'),
        ('pasteleria', 'Pastelería'),
        ('sandwich', 'Sandwich'),
        ('otros', 'Otros'),
    ]

    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.IntegerField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre