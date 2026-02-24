from django.db import models
from catalogos.models import Categoria, Sucursal

class Articulo(models.Model):
    ESTADO_CHOICES = (
        (0, 'Inactivo'),
        (1, 'Activo'),
    )

    id_articulo = models.AutoField(primary_key=True)
    codigo = models.CharField(max_length=50, blank=True, null=True)
    nombre = models.CharField(max_length=200, db_index=True)  # búsqueda por este campo
    descripcion = models.TextField(blank=True, null=True)
    id_categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, db_column='id_categoria')
    precio_compra = models.DecimalField(max_digits=12, decimal_places=2)
    precio_venta = models.DecimalField(max_digits=12, decimal_places=2)
    cantidad_stock = models.IntegerField()
    cantidad_minima = models.IntegerField()
    estado = models.IntegerField(choices=ESTADO_CHOICES, default=1)
    id_sucursal = models.ForeignKey(Sucursal, on_delete=models.PROTECT, db_column='id_sucursal')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    fecha_ultima_compra = models.DateField(blank=True, null=True)

    class Meta:
        db_table = 'articulo_articulo'
        verbose_name_plural = 'Artículos'

    def __str__(self):
        return self.nombre