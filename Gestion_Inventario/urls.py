from django.urls import path, include
from rest_framework import routers
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from .views import home_inventario, ProductoViewSet, crear_producto, editar_producto, eliminar_producto

app_name = 'Gestion_Inventario'

router = routers.DefaultRouter()
router.register(r'ProductoApi', ProductoViewSet)

urlpatterns = [
    path('', home_inventario, name='home_inventario'),
    path('crear/', crear_producto, name='crear_producto'),
    path('editar/<int:id_producto>/', editar_producto, name='editar_producto'),
    path('eliminar/<int:id_producto>/', eliminar_producto, name='eliminar_producto'),
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
