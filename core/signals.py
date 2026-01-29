from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Tarea, Proyecto


def recalcular_progreso_proyecto(proyecto):
    tareas = proyecto.tareas.all()

    if tareas.exists():
        promedio = sum(t.progreso for t in tareas) // tareas.count()
        proyecto.progreso = promedio
    else:
        proyecto.progreso = 0

    proyecto.save(update_fields=['progreso'])


@receiver(post_save, sender=Tarea)
def actualizar_progreso_proyecto_save(sender, instance, **kwargs):
    recalcular_progreso_proyecto(instance.proyecto)


@receiver(post_delete, sender=Tarea)
def actualizar_progreso_proyecto_delete(sender, instance, **kwargs):
    recalcular_progreso_proyecto(instance.proyecto)
