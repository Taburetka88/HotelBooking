from django.shortcuts import render
from rest_framework.exceptions import ValidationError
from rest_framework.viewsets import ModelViewSet
from .models import Room, Booking
from .serializers import RoomSerializer, BookingSerializer
from .services import booking_available, booking_update_available


# Create your views here.

class RoomViewSet(ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    lookup_field = 'room_number'

class BookingViewSet(ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        room_number = self.request.query_params.get('room_number')
        if room_number:
            queryset = queryset.filter(room__room_number=room_number)

        return queryset

    def perform_create(self, serializer):
        room = serializer.validated_data['room']
        date_start = serializer.validated_data['date_start']
        date_end = serializer.validated_data['date_end']

        if not booking_available(room = room, date_start=date_start,date_end=date_end):
            raise ValidationError('Room is booked')
        serializer.save()

    def perform_update(self, serializer):
        booking_id = self.get_object().id
        room = serializer.validated_data['room']
        date_start = serializer.validated_data['date_start']
        date_end = serializer.validated_data['date_end']

        if not booking_update_available(room=room, date_start=date_start, date_end=date_end,booking_id=booking_id):
            raise ValidationError('Room is booked')
        serializer.save()


