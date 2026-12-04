from django.urls import path, include
from rest_framework import routers
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from . import views

app_name = 'Usuarios'

router = routers.DefaultRouter()
router.register(r'usuariosrest', views.UsuarioViewSet)
router.register(r'empresasrest', views.EmpresaViewSet, basename='empresasrest')
router.register(r'tercerosrest', views.TerceroViewSet, basename='tercerosrest')

urlpatterns = [
    path('', views.home, name='home'),
    path('empresa/', views.crear_empresa, name='crear_empresa'),
    path('empresa/editar/<int:id_empresa>/', views.editar_empresa, name='editar_empresa'),
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='Usuarios:schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='Usuarios:schema'), name='redoc'),
]