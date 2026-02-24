from django.db import models
from catalogos.models import Pais

class Proveedor(models.Model):
    TIPO_CHOICES = (
        ('1', 'Nacional'),
        ('2', 'Regional'),
        ('3', 'Internacional'),
    )
    ESTADO_CHOICES = (
        ('0', 'Inactivo'),
        ('1', 'Activo'),
    )

    id_proveedor = models.AutoField(primary_key=True)
    codigo = models.CharField(max_length=20, blank=True, null=True)
    nombre = models.CharField(max_length=200, db_index=True)  # búsqueda por este campo
    ruc = models.CharField(max_length=20, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(max_length=254, blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    contacto = models.CharField(max_length=100, blank=True, null=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='1')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='1')
    plazo_entrega = models.IntegerField(default=7)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    id_pais = models.ForeignKey(Pais, on_delete=models.PROTECT, db_column='id_pais')

    class Meta:
        db_table = 'proveedor_proveedor'
        verbose_name_plural = 'Proveedores'

    def __str__(self):
        return self.nombre