from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from .models import Serie
from .serializers import SerieSerializer

# Vista para el mensaje de bienvenida
class IndexView(APIView):
    def get(self, request):
        return Response({'mensaje': 'servidor activo'})

# Vistas genéricas para la API de Series
class SerieListCreateView(generics.ListCreateAPIView):
    queryset = Serie.objects.all()
    serializer_class = SerieSerializer

class SerieRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Serie.objects.all()
    serializer_class = SerieSerializer