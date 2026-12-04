from django.conf import settings
from django.shortcuts import render

from .lector import leer_alumnos


def inicio(request):
    alumnos = leer_alumnos(settings.BASE_DIR / "calificaciones.xlsx")
    return render(request, "index.html", {"alumnos": alumnos})
