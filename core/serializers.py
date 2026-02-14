from rest_framework import serializers
# IMPORTANTE: Aquí importamos los dos modelos
from .models import Escuela, SolicitudIngreso 

# --- Serializer 1: Para la Escuela ---
class EscuelaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Escuela
        fields = '__all__'

# --- Serializer 2: Para la Solicitud (ESTE ES EL QUE FALTABA) ---
class SolicitudIngresoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SolicitudIngreso
        fields = ['id','escuela', 'nombre_tutor', 'telefono', 'email', 'nombre_alumno', 'grado_interes', 'comentarios']