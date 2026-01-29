from rest_framework import serializers
from .models import Cliente, Proyecto, Tarea, SubTarea


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = [
            'id',
            'nombre',
            'email',
            'empresa',
            'activo',
            'fecha_creacion'
        ]
        read_only_fields = ['fecha_creacion']


class ProyectoSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(
        source='cliente.nombre',
        read_only=True
    )

    class Meta:
        model = Proyecto
        fields = [
            'id',
            'nombre',
            'descripcion',
            'estado',
            'progreso',
            'cliente',
            'cliente_nombre',
            'fecha_inicio',
            'fecha_entrega'
        ]

    def validate_progreso(self, value):
        if not 0 <= value <= 100:
            raise serializers.ValidationError(
                "El progreso debe estar entre 0 y 100"
            )
        return value


class SubTareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubTarea
        fields = [
            'id',
            'titulo',
            'completada',
            'tarea',
            'fecha_creacion'
        ]
        read_only_fields = ['fecha_creacion']


class TareaSerializer(serializers.ModelSerializer):
    subtareas = SubTareaSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Tarea
        fields = [
            'id',
            'titulo',
            'descripcion',
            'estado',
            'progreso',
            'proyecto',
            'fecha_creacion',
            'subtareas'
        ]
        read_only_fields = ['fecha_creacion']

    def validate_progreso(self, value):
        if not 0 <= value <= 100:
            raise serializers.ValidationError(
                "El progreso debe estar entre 0 y 100"
            )
        return value
