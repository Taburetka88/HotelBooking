from django.db import models
from django.db.models import CASCADE


# Create your models here.
class Room(models.Model):
    room_number = models.IntegerField(unique=True)
    room_description = models.TextField()
    room_price = models.DecimalField(max_digits=10,decimal_places=2)



class Booking(models.Model):
    date_start = models.DateField()
    date_end = models.DateField()
    room = models.ForeignKey(Room, on_delete=CASCADE)

