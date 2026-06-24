from rest_framework import serializers
from .models import Cafeteria, Categoria, DetallePedido, Pago, Pedido, Producto, Rol, Usuario


class CafeteriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cafeteria
        fields = "__all__"


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = "__all__"


class DetallePedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetallePedido
        fields = "__all__"


class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = "__all__"


class PedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pedido
        fields = "__all__"


class ProductoSerializer(serializers.ModelSerializer):
    Categoria = CategoriaSerializer(
        source='id_categoria',
        read_only=True
    )

    class Meta:
        model = Producto
        fields = "__all__"


class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = "__all__"


class UsuarioSerializer(serializers.ModelSerializer):
    Rol = RolSerializer(
        source='id_rol',
        read_only=True
    )

    class Meta:
        model = Usuario
        fields = "__all__"