from .models import Booking


def booking_available(date_start, date_end, room):
    conflict = Booking.objects.filter(date_start__lt= date_end, date_end__gt=date_start, room=room).exists()
    return not conflict
def booking_update_available(date_start, date_end, room,booking_id):
    conflict = Booking.objects.filter(date_start__lt=date_end, date_end__gt=date_start, room=room).exclude(id = booking_id).exists()
    return not conflict