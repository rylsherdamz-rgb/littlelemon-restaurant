from django.shortcuts import render
from django.http import JsonResponse
from django.core import serializers
from datetime import datetime
from .forms import BookingForm
from .models import Booking, MenuItem


def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {'form': form}
    return render(request, 'book.html', context)


def bookings(request):
    date_param = request.GET.get('date', '')
    if date_param:
        bookings_data = Booking.objects.filter(reservation_date=date_param)
    else:
        bookings_data = Booking.objects.all()

    slot_map = {}
    if date_param:
        for b in bookings_data:
            slot = b.reservation_slot
            slot_map[slot] = slot_map.get(slot, 0) + 1

    bookings_list = []
    for b in bookings_data:
        bookings_list.append({
            'id': b.id,
            'first_name': b.first_name,
            'reservation_date': str(b.reservation_date),
            'reservation_slot': b.reservation_slot,
        })

    response_data = {
        'bookings': bookings_list,
        'date': date_param,
    }

    if date_param:
        response_data['booked_slots'] = list(slot_map.keys())

    return JsonResponse(response_data, safe=False)


def reservations(request):
    date_param = request.GET.get('date', '')
    if date_param:
        bookings_data = Booking.objects.filter(reservation_date=date_param)
    else:
        bookings_data = Booking.objects.all()

    bookings_json = []
    for b in bookings_data:
        bookings_json.append({
            'id': b.id,
            'first_name': b.first_name,
            'reservation_date': str(b.reservation_date),
            'reservation_slot': b.reservation_slot,
        })

    context = {
        'bookings': bookings_data,
        'bookings_json': bookings_json,
    }
    return render(request, 'reservations.html', context)


def menu(request):
    items = MenuItem.objects.all().order_by('name')
    return render(request, 'menu.html', {'items': items})


def menu_item(request, pk):
    item = MenuItem.objects.get(pk=pk)
    return render(request, 'menu_item.html', {'item': item})