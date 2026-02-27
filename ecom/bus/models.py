from django.db import models
from django.contrib.auth.models import User

class Bus(models.Model):

    BUS_TYPE_CHOICES = (
        ('AC', 'AC'),
        ('NON_AC', 'Non-AC'),
        ('SLEEPER', 'Sleeper'),
    )

    bus_name = models.CharField(max_length=100)
    bus_number = models.CharField(max_length=20, unique=True)
    bus_type = models.CharField(max_length=20, choices=BUS_TYPE_CHOICES)

    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)

    total_seats = models.PositiveIntegerField()
    available_seats = models.PositiveIntegerField()

    price_per_seat = models.DecimalField(max_digits=8, decimal_places=2)

    departure_time = models.TimeField()
    arrival_time = models.TimeField()

    bus_image = models.ImageField(upload_to='bus_images/')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bus_name} ({self.bus_number})"




class Booking(models.Model):

    STATUS_CHOICES = (
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True)
    bus = models.ForeignKey('Bus', on_delete=models.CASCADE,null=True)

    travel_date = models.DateField(null=True)
    seat_number = models.CharField(max_length=5,null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='CONFIRMED')

    booking_date = models.DateTimeField(auto_now_add=True,null=True)

    def __str__(self):
        return f"{self.user.username} - {self.bus.bus_name}"