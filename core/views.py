from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate # IMPORTANTE: El portero de seguridad

from .models import Escuela, SolicitudIngreso
from .serializers import EscuelaSerializer, SolicitudIngresoSerializer

# --- VISTA 1: Obtener datos de la escuela (Logo, colores, etc) ---
class EscuelaDetalleView(generics.RetrieveAPIView):
    queryset = Escuela.objects.all()
    serializer_class = EscuelaSerializer
    lookup_field = 'slug'

# --- VISTA 2: Guardar una nueva solicitud (POST) ---
class CrearSolicitudView(generics.CreateAPIView):
    queryset = SolicitudIngreso.objects.all()
    serializer_class = SolicitudIngresoSerializer

# --- VISTA 3: Ver la lista de solicitudes (GET) ---
# Ordenadas por fecha: las más nuevas primero
class SolicitudesListView(generics.ListAPIView):
    queryset = SolicitudIngreso.objects.all().order_by('-fecha_creacion')
    serializer_class = SolicitudIngresoSerializer

# --- VISTA 4: Ver detalle, actualizar o borrar una solicitud (GET, PATCH, DELETE) ---
class SolicitudDetalleView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SolicitudIngreso.objects.all()
    serializer_class = SolicitudIngresoSerializer

# --- VISTA 5: Login para el Director (POST) ---
class LoginDirectorView(APIView):
    def post(self, request):
        # Recibimos usuario y contraseña
        # .strip() ELIMINA LOS ESPACIOS accidentalmente puestos por el celular al principio o final
        username = request.data.get('username', '').strip()
        password = request.data.get('password', '').strip()

        # --- CHIVATO: Muestra en la terminal negra qué está llegando ---
        print(f"👀 INTENTO LOGIN -> Usuario: '{username}' | Password: '{password}'")
        # -------------------------------------------------------------

        # Verificamos si existe
        user = authenticate(username=username, password=password)

        if user is not None:
            print("✅ ¡ACCESO CONCEDIDO!")
            return Response({"mensaje": "Bienvenido Director", "ok": True}, status=status.HTTP_200_OK)
        else:
            print("❌ ACCESO DENEGADO")
            return Response({"mensaje": "Usuario o contraseña incorrectos", "ok": False}, status=status.HTTP_401_UNAUTHORIZED)