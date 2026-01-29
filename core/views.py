from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import Cliente, Proyecto, Tarea, SubTarea
from .serializers import (
    ClienteSerializer,
    ProyectoSerializer,
    TareaSerializer,
    SubTareaSerializer
)

class ClienteViewSet(ModelViewSet):
    queryset = Cliente.objects.filter(activo=True)
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticated]

    def perform_destroy(self, instance):
        instance.activo = False
        instance.save()

class ProyectoViewSet(ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['estado', 'cliente']

class TareaViewSet(ModelViewSet):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['proyecto', 'estado']

class SubTareaViewSet(ModelViewSet):
    queryset = SubTarea.objects.all()
    serializer_class = SubTareaSerializer
    permission_classes = [IsAuthenticated]


