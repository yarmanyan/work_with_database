from django.shortcuts import render, redirect, get_object_or_404
from .models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    template = 'catalog.html'

    sort_by = request.GET.get('sort', 'name')

    # Добавляем поддержку min_price и max_price
    sort_options = {
        'name': 'name',  # по названию (А-Я)
        '-name': '-name',  # по названию (Я-А) — если добавите в шаблон
        'price': 'price',  # по цене (возрастание) — если добавите в шаблон
        '-price': '-price',  # по цене (убывание) — если добавите в шаблон
        'min_price': 'price',  # ← ДОБАВИТЬ! начиная с дешёвых
        'max_price': '-price',  # ← ДОБАВИТЬ! начиная с дорогих
    }

    order_by = sort_options.get(sort_by, 'name')
    phones = Phone.objects.all().order_by(order_by)

    context = {
        'phones': phones,
        'current_sort': sort_by,
    }

    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'

    phone = get_object_or_404(Phone, slug=slug)

    context = {
        'phone': phone,
    }

    return render(request, template, context)