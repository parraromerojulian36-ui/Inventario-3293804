from django.urls import path, include
from rest_framework import routers
from . import views

app_name = 'Gestion_Ventas'

router = routers.DefaultRouter()
router.register(r'ventasrest', views.VentaViewSet, basename='ventasrest')

urlpatterns = [
    path('pos/', views.registrar_venta, name='registrar_venta'),
    path('historial/', views.historial_ventas, name='historial_ventas'),
    path('api/', include(router.urls)),
]
