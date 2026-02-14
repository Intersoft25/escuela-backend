from django.contrib import admin
from .models import Escuela, SolicitudIngreso  # <--- IMPORTANTE: Aquí importamos la nueva tabla

# Registro de la Escuela (Ya lo tenías)
@admin.register(Escuela)
class EscuelaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug', 'ubicacion_mapa')
    prepopulated_fields = {'slug': ('nombre',)}

# Registro de Solicitudes (ESTO ES LO NUEVO)
@admin.register(SolicitudIngreso)
class SolicitudIngresoAdmin(admin.ModelAdmin):
    list_display = ('nombre_tutor', 'telefono', 'escuela', 'fecha_creacion', 'leido')
    list_filter = ('escuela', 'leido', 'fecha_creacion')
    readonly_fields = ('fecha_creacion',)