from django.db import models


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    empresa = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Proyecto(models.Model):
    ESTADOS = [
        ("Pendiente", "Pendiente"),
        ("En Desarrollo", "En Desarrollo"),
        ("En Pruebas", "En Pruebas"),
        ("Finalizado", "Finalizado"),
    ]

    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS)
    progreso = models.PositiveIntegerField(default=0)
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name="proyectos"
    )
    fecha_inicio = models.DateField()
    fecha_entrega = models.DateField()

    def __str__(self):
        return self.nombre


class Tarea(models.Model):
    ESTADOS = [
        ("Pendiente", "Pendiente"),
        ("En Progreso", "En Progreso"),
        ("Bloqueada", "Bloqueada"),
        ("Completada", "Completada"),
    ]

    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS)
    progreso = models.PositiveIntegerField()
    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.CASCADE,
        related_name="tareas"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class SubTarea(models.Model):
    titulo = models.CharField(max_length=100)
    completada = models.BooleanField(default=False)
    tarea = models.ForeignKey(
        Tarea,
        on_delete=models.CASCADE,
        related_name="subtareas"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
