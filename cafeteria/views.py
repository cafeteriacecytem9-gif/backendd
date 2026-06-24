from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone

from .models import (
    Cafeteria,
    Categoria,
    DetallePedido,
    Pago,
    Pedido,
    Producto,
    Rol,
    Usuario
)

from .serializers import (
    CafeteriaSerializer,
    CategoriaSerializer,
    DetallePedidoSerializer,
    PagoSerializer,
    PedidoSerializer,
    ProductoSerializer,
    RolSerializer,
    UsuarioSerializer
)


class CafeteriaViewSet(viewsets.ModelViewSet):
    queryset = Cafeteria.objects.all()
    serializer_class = CafeteriaSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class DetallePedidoViewSet(viewsets.ModelViewSet):
    queryset = DetallePedido.objects.select_related(
        'id_producto',
        'id_pedido'
    ).all()
    serializer_class = DetallePedidoSerializer


class PagoViewSet(viewsets.ModelViewSet):
    queryset = Pago.objects.all()
    serializer_class = PagoSerializer


class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.select_related(
        'id_usuario'
    ).all()
    serializer_class = PedidoSerializer

    @action(detail=False, methods=['post'])
    def realizar_compra(self, request):

        carrito = request.data.get("carrito", [])
        id_usuario = request.data.get("id_usuario")

        if not carrito:
            return Response(
                {"error": "El carrito está vacío"},
                status=400
            )

        try:

            usuario = Usuario.objects.get(
                id_usuario=id_usuario
            )

            cantidades = {}

            for item in carrito:

                id_producto = item["id_producto"]

                cantidades[id_producto] = (
                    cantidades.get(id_producto, 0) + 1
                )

            total = 0

            for id_producto, cantidad in cantidades.items():

                producto = Producto.objects.get(
                    id_producto=id_producto
                )

                if producto.stock < cantidad:
                    return Response(
                        {
                            "error":
                            f"Stock insuficiente para {producto.nombre}"
                        },
                        status=400
                    )

                total += float(producto.precio) * cantidad

            pedido = Pedido.objects.create(
                id_usuario=usuario,
                fecha=timezone.now(),
                total=total,
                estado="Pendiente",
                observaciones=""
            )

            for id_producto, cantidad in cantidades.items():

                producto = Producto.objects.get(
                    id_producto=id_producto
                )

                subtotal = float(producto.precio) * cantidad

                DetallePedido.objects.create(
                    id_pedido=pedido,
                    id_producto=producto,
                    cantidad=cantidad,
                    precio_unitario=producto.precio,
                    subtotal=subtotal
                )

                producto.stock = producto.stock - cantidad
                producto.save()

            return Response({
                "mensaje": "Compra realizada correctamente",
                "pedido": pedido.id_pedido
            })

        except Exception as e:

            return Response(
                {"error": str(e)},
                status=500
            )


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.select_related(
        'id_categoria'
    ).all()
    serializer_class = ProductoSerializer


class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.select_related(
        'id_rol'
    ).all()
    serializer_class = UsuarioSerializer