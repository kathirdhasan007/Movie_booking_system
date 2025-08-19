from django.urls import path
from . import views

app_name = 'booking'

urlpatterns = [
    path('',views.movie_list,name= 'movie_list'),
    path('movie/<int:movie_id>/', views.show_list, name='show_list'),
    path('show/<int:show_id>/', views.select_or_book_seats,name ='select_seats'),
    path('success/<int:booking_id>/', views.booking_success, name='success'),
    path('screen/<int:screen_id>/seats/', views.seat_selection, name='seat_selection'),
    path('show/<int:show_id>/book/', views.select_or_book_seats, name='select_or_book_seats'),
]



from django.apps import AppConfig

class BookingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'booking'

    def ready(self):
        import booking.signals
