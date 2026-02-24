from django.db import models

class Categoria(models.Model):
    id_categoria = models.AutoField(primary_key=True)
    descripcion = models.CharField(max_length=100)

    class Meta:
        db_table = 'cat_categoria'
        verbose_name_plural = 'Categorías'

    def __str__(self):
        return self.descripcion

class Sucursal(models.Model):
    id_sucursal = models.AutoField(primary_key=True)
    descripcion = models.CharField(max_length=100)

    class Meta:
        db_table = 'cat_sucursal'
        verbose_name_plural = 'Sucursales'

    def __str__(self):
        return self.descripcion

class Departamento(models.Model):
    id_departamento = models.AutoField(primary_key=True)
    descripcion = models.CharField(max_length=100)

    class Meta:
        db_table = 'cat_departamento'
        verbose_name_plural = 'Departamentos'

    def __str__(self):
        return self.descripcion

class Pais(models.Model):
    id_pais = models.AutoField(primary_key=True)
    descripcion = models.CharField(max_length=100)

    class Meta:
        db_table = 'cat_pais'
        verbose_name_plural = 'Países'

    def __str__(self):
        return self.descripcion