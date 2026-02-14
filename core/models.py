from django.db import models

class Escuela(models.Model):
    # --- Identidad Visual ---
    nombre = models.CharField(max_length=200, verbose_name="Nombre del Colegio")
    slug = models.SlugField(unique=True, help_text="Identificador único para la URL (ej: serranias-puntanas)")
    logo = models.ImageField(upload_to='logos/', verbose_name="Logo de la Institución")
    color_primario = models.CharField(max_length=7, default="#2c3e50", help_text="Código Hexadecimal (ej: #2c3e50)")
    color_secundario = models.CharField(max_length=7, default="#3498db", help_text="Código Hexadecimal (ej: #3498db)")

    # --- Redes Sociales y Contacto ---
    sitio_web = models.URLField(blank=True, null=True, verbose_name="Sitio Web Oficial")
    whatsapp = models.CharField(max_length=20, blank=True, help_text="Número con código de país (ej: 549266...)")
    facebook = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    tiktok = models.URLField(blank=True, null=True)
    ubicacion_mapa = models.TextField(blank=True, help_text="Pegar aquí el código HTML del mapa de Google (iframe)")

    # --- Inscripciones y Gestión ---
    solicitar_entrevista = models.URLField(blank=True, verbose_name="Link: Solicitar Entrevista")
    inscripcion_inicial = models.URLField(blank=True, verbose_name="Link: Inscripción Nivel Inicial")
    inscripcion_primario = models.URLField(blank=True, verbose_name="Link: Inscripción Nivel Primario")
    inscripcion_secundario = models.URLField(blank=True, verbose_name="Link: Inscripción Nivel Secundario")
    
    # --- Institucional ---
    proyecto_educativo = models.FileField(upload_to='docs/', blank=True, verbose_name="PDF Proyecto Educativo 2026")
    postulaciones_docentes = models.URLField(blank=True, verbose_name="Link: Recepción de CV Docente")

    # --- Listas de Materiales (PDFs o Links) ---
    materiales_inicial = models.FileField(upload_to='materiales/', blank=True, verbose_name="PDF Materiales Nivel Inicial")
    materiales_ciclo1 = models.FileField(upload_to='materiales/', blank=True, verbose_name="PDF Materiales 1°, 2° y 3° Grado")
    materiales_ciclo2 = models.FileField(upload_to='materiales/', blank=True, verbose_name="PDF Materiales 4°, 5° y 6° Grado")

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Escuela"
        verbose_name_plural = "Escuelas"

# --- PEGAR AL FINAL DE core/models.py ---
class SolicitudIngreso(models.Model):
    escuela = models.ForeignKey(Escuela, related_name='solicitudes', on_delete=models.CASCADE)
    nombre_tutor = models.CharField(max_length=150)
    telefono = models.CharField(max_length=50)
    email = models.EmailField(blank=True, null=True)
    nombre_alumno = models.CharField(max_length=150, blank=True, null=True)
    grado_interes = models.CharField(max_length=100, blank=True, null=True)
    comentarios = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nombre_tutor} - {self.escuela.nombre}"