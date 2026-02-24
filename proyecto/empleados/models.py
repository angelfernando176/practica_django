from django.db import models
from catalogos.models import Departamento

class Empleado(models.Model):
    id_empleado = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, db_index=True)  # búsqueda por este campo
    email = models.EmailField(max_length=254, blank=True, null=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    fecha_contratacion = models.DateField()
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    id_departamento = models.ForeignKey(Departamento, on_delete=models.PROTECT, db_column='id_departamento')

    class Meta:
        db_table = 'empleados_empleado'
        verbose_name_plural = 'Empleados'

    def __str__(self):
        return f"{self.nombre} {self.apellido}"