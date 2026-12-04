from django.contrib import admin
from .models import Empresa,Tercero,PerfilEmpleado


# Register your models here.

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ('razon_social', 'tipo_comercio', 'identificacion', 'correo', 'contacto')
    search_fields = ('razon_social', 'identificacion')

@admin.register(Tercero)
class TerceroAdmin(admin.ModelAdmin):
    list_display = ('nombre_razon_social', 'tipo_tercero', 'tipo_documento', 'numero_documento', 'telefono', 'activo')
    list_filter = ('tipo_tercero', 'activo')
    search_fields = ('nombre_razon_social', 'numero_documento')

@admin.register(PerfilEmpleado)
class PerfilEmpleadoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'cedula', 'cargo', 'telefono')
    search_fields = ('usuario__username', 'cedula', 'cargo')
    
