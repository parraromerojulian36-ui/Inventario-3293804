from django.shortcuts import render
from rest_framework import viewsets, filters
from .models import Producto
from .serializer import ProductoSerializer


def home_inventario(request):
    return render(request, 'Inventario/home.html')


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre_producto', 'codigo_barras', 'sku_interno', 'categoria']
    ordering_fields = ['nombre_producto', 'precio_venta', 'stock_actual']
