from django.db import models 
from django.conf import settings
from django.utils import timezone

class Movie(models.Model):
    title = models.CharField(max_length=200)
    duration_minutes = models.PositiveIntegerField()
    description = models.TextField(blank = True)
    poster = models.ImageField(upload_to = "poster/", blank = True,null = True)

    def __str__(self):
        return self.title

class Theater(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField(blank=True) 

    def __str__(self):
        return self.name   
    
class Screen(models.Model):
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    rows = models.PositiveIntegerField(default=10)
    cols = models.PositiveIntegerField(default=10)

    def __str__(self):
        return f"{self.theater.name} - {self.name}"
    
class Show(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    screen = models.ForeignKey(Screen,on_delete=models.CASCADE)
    start_time = models.DateTimeField()

    class Meta:
        ordering = ['start_time']

    def __str__(self):
        return f"{self.movie.title} @{self.start_time:%Y-%m-%d %H:%M}"

class Seat(models.Model):
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE)
    row = models.PositiveIntegerField()
    col = models.PositiveIntegerField()
    label = models.CharField(max_length=20)


    class Meta:
        unique_together = ('screen', 'row', 'col')

    def __str__(self):
        return f"{self.label} ({self.screen})"
    
class ShowSeat(models.Model):
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='show_seats')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)
    is_booked = models.BooleanField(default=False)

    class Meta:
        unique_together = ("show","seat")

class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,null = True, blank = True)
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    total_amount = models.DecimalField(max_digits=8,decimal_places=2, default=0)

class BookingSeat(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="seats")
    show_seat = models.ForeignKey(ShowSeat, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=6, decimal_places=2)

