from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Show, ShowSeat

@receiver(post_save, sender = Show)
def create_show_seats(sender, instance, created, **kwargs):
    if created:
        seats = instance.screen.seats.all()
        ShowSeat.object.bulk_create([
            ShowSeat(Show = instance, seat = seat) for seat in seats
        ])