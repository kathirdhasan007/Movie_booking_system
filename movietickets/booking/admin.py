from django.contrib import admin
from .models import Movie, Show, Screen, Theater, Seat, ShowSeat, Booking, BookingSeat

@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    list_display = ('id', 'movie', 'screen', 'start_time')

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        # If it's a new show (not editing an existing one)
        if not change:
            seats = Seat.objects.filter(screen=obj.screen)
            for seat in seats:
                ShowSeat.objects.get_or_create(show=obj, seat=seat)

@admin.register(ShowSeat)
class ShowSeatAdmin(admin.ModelAdmin):
    list_display = ('id', 'seat', 'show')

# Other models
admin.site.register(Movie)
admin.site.register(Screen)
admin.site.register(Theater)
admin.site.register(Seat)
admin.site.register(Booking)
admin.site.register(BookingSeat)
