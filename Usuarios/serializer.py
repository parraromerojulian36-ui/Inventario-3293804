from rest_framework import serializers
from django.contrib.auth.models import User, Group
from .models import Empresa, Tercero, PerfilEmpleado


class PerfilEmpleadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PerfilEmpleado
        fields = ['cedula', 'telefono', 'cargo']


class UsuarioSerializer(serializers.ModelSerializer):
    perfil = PerfilEmpleadoSerializer(required=False)
    rol = serializers.SlugRelatedField(
        many=True,
        slug_field='name',
        queryset=Group.objects.all(),
        source='groups',
        required=False
    )

    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'first_name', 'last_name', 'email', 'is_active', 'rol', 'perfil']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        perfil_data = validated_data.pop('perfil', None)
        grupos = validated_data.pop('groups', [])
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        user.groups.set(grupos)
        if perfil_data:
            PerfilEmpleado.objects.create(usuario=user, **perfil_data)
        return user


class TerceroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tercero
        fields = '__all__'


class EmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Empresa
        fields = '__all__'