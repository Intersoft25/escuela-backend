from django.contrib import admin
from django.urls import path
# IMPORTANTE: Aquí importamos todas las vistas, incluida LoginDirectorView
from core.views import EscuelaDetalleView, CrearSolicitudView, SolicitudesListView, SolicitudDetalleView, LoginDirectorView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Rutas de la Escuela y Solicitudes
    path('api/escuela/<slug:slug>/', EscuelaDetalleView.as_view(), name='escuela-detalle'),
    path('api/solicitud/crear/', CrearSolicitudView.as_view(), name='crear-solicitud'),
    path('api/solicitud/lista/', SolicitudesListView.as_view(), name='lista-solicitudes'),
    path('api/solicitud/<int:pk>/', SolicitudDetalleView.as_view(), name='detalle-solicitud'),

    # --- ¡ESTA ES LA LÍNEA QUE FALTABA! (La Puerta del Login) ---
    path('api/login/', LoginDirectorView.as_view(), name='login-director'),
]