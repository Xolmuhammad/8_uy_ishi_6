from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .serializers import *
from .models import *

class CarViewSet(ModelViewSet):
    serializer_class = CarSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Car.objects.all()

    def get_serializer_class(self):
        return CarSerializer


class BrandViewSet(ModelViewSet):
    serializer_class = BrandSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Brand.objects.all()

    def get_serializer_class(self):
        return BrandSerializer
