from django.db import models


class Booking(models.Model):
    first_name = models.CharField(max_length=200)
    reservation_date = models.DateField()
    reservation_slot = models.SmallIntegerField(default=10)

    def __str__(self):
        return f"{self.first_name} - {self.reservation_date} @ {self.reservation_slot}:00"


class MenuItem(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField(max_length=1000, default='')
    image = models.ImageField(upload_to='menu_items/', blank=True, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name