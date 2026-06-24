from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router =DefaultRouter()

router.register('cafeteria', CafeteriaViewSet)
router.register('categoria', CategoriaViewSet)
router.register('producto', ProductoViewSet)
router.register('usuario', UsuarioViewSet)
router.register('pedido', PedidoViewSet)
router.register('detalle', DetallePedidoViewSet)
router.register('pago', PagoViewSet)
router.register('rol', RolViewSet)

urlpatterns = [
    path('', include(router.urls)),
]