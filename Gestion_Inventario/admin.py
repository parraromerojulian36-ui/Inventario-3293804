from django.contrib import admin
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre_producto', 'codigo_barras', 'categoria', 'subcategoria', 'precio_venta', 'stock_actual', 'estado')
    search_fields = ('nombre_producto', 'codigo_barras', 'registro_ica', 'lote')
    list_filter = ('categoria', 'subcategoria', 'estado')

    class Media:
        js = ('Gestion_Inventario/js/subcategoria.js',)
