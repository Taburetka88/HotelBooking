from booking.models import Booking, Room

from rest_framework import serializers


class BookingSerializer(serializers.ModelSerializer):

    room = serializers.SlugRelatedField(queryset=Room.objects.all(),
                                        slug_field='room_number')

    class Meta:
        model = Booking
        fields = ('date_start', 'date_end', 'room', 'id')

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ('room_number','room_price','room_description')

