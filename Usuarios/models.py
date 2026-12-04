from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Empresa(models.Model):
    
    TIPO_RAZON_CHOICES = [
        ('persona', 'Es persona'),
        ('empresa', 'Empresa'),
    ]
    
    TIPO_DOC_CHOICES = [
        ('NIT', 'NIT'),
        ('CC', 'Cédula de Ciudadanía'),
        ('CE', 'Cédula de Extranjería'),
    ]
    TIPO_COMERCIO_CHOICES = [
        ('Supermercado', 'Supermercado'),
        ('Farmacia', 'Farmacia'),
        ('Ropa', 'Ropa'),
        ('Ferreteria', 'Ferretería'),
        ('Tecnologia', 'Tecnología'),
        ('Restaurante', 'Restaurante'),
        ('Agropecuario', 'Agropecuario'),
        ('Taller Mecanico', 'Taller Mecánico'),
        ('Insumos Limpieza', 'Insumos Limpieza'),
    ]
        
    tipo_comercio = models.CharField(max_length=50, choices=TIPO_COMERCIO_CHOICES, default='Tipo de comercio')
    tipo_razon_social = models.CharField(max_length=10, choices=TIPO_RAZON_CHOICES, default='empresa')
    razon_social = models.CharField(max_length=200 )
    serial = models.CharField(max_length=100, )
    tipo_identificacion = models.CharField(max_length=5, choices=TIPO_DOC_CHOICES, default='NIT')
    identificacion = models.CharField(max_length=20)
    digito_verificacion = models.CharField(max_length=1, blank=True, null=True, verbose_name="Dígito Verificación")
    correo = models.EmailField()
    direccion = models.CharField(max_length=255, blank=True, null=True)
    contacto = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.razon_social
    
class Tercero(models.Model):
    TIPO_TERCERO_CHOICES = [
        ('cliente', 'Cliente'),
        ('proveedor', 'Proveedor'),
        ('ambos', 'Cliente y Proveedor'),
    ]

    TIPO_DOC_CHOICES = [
        ('CC', 'Cédula de Ciudadanía'),
        ('NIT', 'NIT'),
        ('CE', 'Cédula de Extranjería'),
        ('PAS', 'Pasaporte'),
    ]

    tipo_tercero = models.CharField(max_length=15, choices=TIPO_TERCERO_CHOICES, default='cliente')
    tipo_documento = models.CharField(max_length=5, choices=TIPO_DOC_CHOICES, default='CC')
    numero_documento = models.CharField(max_length=20, unique=True)
    nombre_razon_social = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    correo = models.EmailField(blank=True, null=True)
    direccion = models.CharField(max_length=255, blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre_razon_social} ({self.get_tipo_tercero_display()})"


class PerfilEmpleado(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    cedula = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    cargo = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.usuario.get_full_name() or self.usuario.username} - {self.cargo}"

    