from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from django.utils import timezone
from .models import Movie, Show, ShowSeat, Booking, BookingSeat,Seat,Screen


def movie_list(request):
    movies = Movie.objects.all().distinct()
    return render(request, 'booking/movie_list.html', {'movies': movies})

def show_list(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    shows = Show.objects.filter(movie=movie, start_time__gte=timezone.now())
    return render(request, 'booking/show_list.html', {'movie': movie, 'shows': shows})

def seat_selection(request, screen_id):
    screen = Screen.objects.get(id=screen_id)
    seats = Seat.objects.filter(screen=screen)

    seat_map = {}
    for seat in seats:
        seat_map.setdefault(seat.row, {})[seat.col] = seat

    row_range = range(screen.rows)
    col_range = range(screen.cols)

    return render(request, 'seat_selection.html', {
        'screen': screen,
        'seat_map': seat_map,
        'row_range': row_range,
        'col_range': col_range
    })


PRICE_PER_SEAT = 150  # You can move this to settings or a config file

def select_or_book_seats(request, show_id):
    show = get_object_or_404(Show, pk=show_id)

    # Auto-generate seats if missing
    if not show.show_seats.exists():
        screen = show.screen
        for row in range(screen.rows):
            for col in range(screen.cols):
                label = f"{chr(65 + row)}{col + 1}"  # A1, B2, etc.
                seat = Seat.objects.get_or_create(label=label, screen=screen)[0]
                ShowSeat.objects.create(show=show, seat=seat, is_booked=False)

    if request.method == 'POST':
        seat_ids = request.POST.getlist('seats')

        if not seat_ids:
            return render(request, 'booking/select_seats.html', {
                'show': show,
                'show_seats': show.show_seats.all(),
                'error': 'Please select at least one seat.'
            })

        seat_pks = [int(s) for s in seat_ids]

        with transaction.atomic():
            locked_seats = ShowSeat.objects.select_for_update().filter(
                pk__in=seat_pks, show=show, is_booked=False
            )

            if locked_seats.count() != len(seat_pks):
                return render(request, 'booking/select_seats.html', {
                    'show': show,
                    'show_seats': show.show_seats.all(),
                    'error': 'Some seats were already booked. Please try again.'
                })

            # Mark seats as booked
            locked_seats.update(is_booked=True)

            # Create booking
            booking = Booking.objects.create(
                show=show,
                total_amount=len(seat_pks) * PRICE_PER_SEAT
            )

            # Link seats to booking
            for seat in locked_seats:
                BookingSeat.objects.create(
                    booking=booking,
                    show_seat=seat,
                    price=PRICE_PER_SEAT
                )

            return redirect('booking:success', booking_id=booking.id)

    return render(request, 'booking/select_seats.html', {
        'show': show,
        'show_seats': show.show_seats.all()
    })

def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    return render(request, 'booking/success.html', {'booking': booking})

def seat_layout_view(request, show_id):
    show = Show.objects.get(id=show_id)
    seats = Seat.objects.filter(show=show).order_by('row', 'number')

    seat_rows = []
    current_row = []
    last_row = None

    for seat in seats:
        if seat.row != last_row:
            if current_row:
                seat_rows.append(current_row)
            current_row = [seat]
            last_row = seat.row
        else:
            current_row.append(seat)

    if current_row:
        seat_rows.append(current_row)

    return render(request, 'seat_layout.html', {
        'seat_rows': seat_rows,
        'show': show,
    })