from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets, filters
from .models import Producto
from .serializer import ProductoSerializer
from .forms import ProductoForm


@login_required
def home_inventario(request):
    productos = Producto.objects.all()
    return render(request, 'Inventario/home.html', {'productos': productos})


@login_required
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Producto creado con éxito!')
            return redirect('Gestion_Inventario:home_inventario')
    else:
        form = ProductoForm()
    return render(request, 'Inventario/crear_producto.html', {'form': form})


@login_required
def editar_producto(request, id_producto):
    producto_obj = get_object_or_404(Producto, pk=id_producto)

    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto_obj)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Los datos del Producto han sido actualizados con éxito!')
            return redirect('Gestion_Inventario:home_inventario')
    else:
        form = ProductoForm(instance=producto_obj)

    return render(request, 'Inventario/editar_producto.html', {'form': form, 'producto': producto_obj})


@login_required
def eliminar_producto(request, id_producto):
    producto_obj = get_object_or_404(Producto, pk=id_producto)

    if request.method == 'POST':
        producto_obj.delete()
        messages.success(request, 'Producto Eliminado.')
        return redirect('Gestion_Inventario:home_inventario')

    return render(request, 'Inventario/confirmar_eliminar.html', {'producto': producto_obj})


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre_producto', 'codigo_barras', 'sku_interno', 'categoria']
    ordering_fields = ['nombre_producto', 'precio_venta', 'stock_actual']
