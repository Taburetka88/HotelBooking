from django.urls import reverse
from rest_framework.test import APITestCase
from .models import Room, Booking

class BookingConflictTests(APITestCase):

    def setUp(self):

        self.room = Room.objects.create(
            room_number=228,
            room_description="room",
            room_price="1337"
        )

        self.existing_booking = Booking.objects.create(
            room=self.room,
            date_start="2026-05-10",
            date_end="2026-05-15"
        )

        self.url = reverse('booking-list')

    def test_booking_conflict_overlap_full_inside(self):

        data = {
            "room": 228,
            "date_start": "2026-05-11",
            "date_end": "2026-05-12"
        }

        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 400)

    def test_booking_conflict_overlap_start_before(self):

        data = {
            "room": 228,
            "date_start": "2026-05-09",
            "date_end": "2026-05-12"
        }

        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 400)

    def test_booking_conflict_overlap_end_after(self):

        data = {
            "room": 228,
            "date_start": "2026-05-14",
            "date_end": "2026-05-20"
        }

        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 400)

    def test_booking_success_no_overlap(self):

        data = {
            "room": 228,
            "date_start": "2026-05-16",
            "date_end": "2026-05-18"
        }

        response = self.client.post(self.url, data)
        self.assertIn(response.status_code, [200, 201])


class BookingUpdateTests(APITestCase):

    def setUp(self):
        self.room = Room.objects.create(
            room_number=228,
            room_description=" ",
            room_price="1"
        )

        self.booking = Booking.objects.create(
            room=self.room,
            date_start="2026-05-10",
            date_end="2026-05-15"
        )

    def test_update_booking_conflict(self):
        """Попытка обновить бронь в конфликтный период"""

        # создаём вторую бронь, которая будет мешать
        Booking.objects.create(
            room=self.room,
            date_start="2026-05-16",
            date_end="2026-05-18"
        )

        url = reverse('booking-detail', kwargs={'pk': self.booking.id})

        data = {
            "room": 228,
            "date_start": "2026-05-17",
            "date_end": "2026-05-19"
        }

        response = self.client.put(url, data)
        self.assertEqual(response.status_code, 400)

    def test_update_booking_success(self):

        url = reverse('booking-detail', kwargs={'pk': self.booking.id})

        data = {
            "room": 228,
            "date_start": "2026-05-20",
            "date_end": "2026-05-22"
        }

        response = self.client.put(url, data)
        self.assertIn(response.status_code, [200, 201])