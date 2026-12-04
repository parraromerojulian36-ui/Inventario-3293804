from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
from .models import Empresa,Tercero
from rest_framework.permissions import DjangoModelPermissions
from .serializer import UsuarioSerializer, EmpresaSerializer, TerceroSerializer

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UsuarioSerializer


class EmpresaViewSet(viewsets.ModelViewSet):
    queryset = Empresa.objects.all()
    serializer_class = EmpresaSerializer
    
class EmpresaViewSet(viewsets.ModelViewSet):
    queryset = Empresa.objects.all()
    serializer_class = EmpresaSerializer
    permission_classes = [DjangoModelPermissions]

class TerceroViewSet(viewsets.ModelViewSet):
    queryset = Tercero.objects.all()
    serializer_class = TerceroSerializer
    permission_classes = [DjangoModelPermissions]
    
def home(request):
    empresas = Empresa.objects.all()
    return render(request, 'Usuarios/home.html', {'empresas': empresas})


@login_required
def datos_empresa(request):
    if request.method == 'POST':
        Empresa.objects.create(
            tipo_razon_social=request.POST.get('tipo_razon_social'),
            razon_social=request.POST.get('razon_social'),
            serial=request.POST.get('serial'),
            tipo_identificacion=request.POST.get('tipo_identificacion'),
            identificacion=request.POST.get('identificacion'),
            tipo_comercio=request.POST.get('tipo_comercio'),
            digito_verificacion=request.POST.get('digito_verificacion'),
            correo=request.POST.get('correo'),
            direccion=request.POST.get('direccion'),
            contacto=request.POST.get('contacto'),
        )
        messages.success(request, '¡Empresa/Persona creada con éxito!')
        return redirect('home')
    return render(request, 'Usuarios/empresa_forms.html')


@login_required
def crear_empresa(request):
    if request.method == 'POST':
        Empresa.objects.create(
            tipo_razon_social=request.POST.get('tipo_razon_social'),
            razon_social=request.POST.get('razon_social'),
            serial=request.POST.get('serial'),
            tipo_identificacion=request.POST.get('tipo_identificacion'),
            identificacion=request.POST.get('identificacion'),
            tipo_comercio=request.POST.get('tipo_comercio'),
            digito_verificacion=request.POST.get('digito_verificacion'),
            correo=request.POST.get('correo'),
            direccion=request.POST.get('direccion'),
            contacto=request.POST.get('contacto'),
        )
        messages.success(request, '¡Empresa/Persona creada con éxito!')
        return redirect('home')
    return render(request, 'Usuarios/empresa_forms.html')


@login_required
def editar_empresa(request, id_empresa):
    empresa_obj = Empresa.objects.filter(id=id_empresa).first()
    if not empresa_obj:
        empresa_obj = Empresa()
    if request.method == 'POST':
        empresa_obj.tipo_razon_social = request.POST.get('tipo_razon_social')
        empresa_obj.razon_social = request.POST.get('razon_social')
        empresa_obj.serial = request.POST.get('serial')
        empresa_obj.tipo_identificacion = request.POST.get('tipo_identificacion')
        empresa_obj.identificacion = request.POST.get('identificacion')
        empresa_obj.tipo_comercio = request.POST.get('tipo_comercio')
        empresa_obj.digito_verificacion = request.POST.get('digito_verificacion')
        empresa_obj.correo = request.POST.get('correo')
        empresa_obj.direccion = request.POST.get('direccion')
        empresa_obj.contacto = request.POST.get('contacto')
        empresa_obj.save()
        messages.success(request, '¡Los datos de la empresa han sido actualizados con éxito!')
        return redirect('home')
    return render(request, 'Usuarios/empresa_forms.html', {'empresa': empresa_obj})
