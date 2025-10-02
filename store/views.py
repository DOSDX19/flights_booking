from django.shortcuts import render
from django.http import JsonResponse
import json
import datetime
from . models import Traveller, Flight, Order, OrderItem
from django.views.generic import DetailView

def flights(request):
    if request.user.is_authenticated:
        traveller = request.user.traveller
        order, created = Order.objects.get_or_create(traveller=traveller, complete=False)
        items = order.orderitem_set.all()
        cart_items = order.get_cart_items
    else:
        items = []
        order = {'get_cart_items':0, 'get_cart_total': 0, 'shipping':False}
        cart_items = order['get_cart_total']

    flights = Flight.objects.all()
    context = {'flights' : flights, 'cart_items': cart_items}
    return render(request, "store/flights.html", context)


def summary(request):
    if request.user.is_authenticated:
        traveller = request.user.traveller
        order, created = Order.objects.get_or_create(traveller=traveller, complete=False)
        items = order.orderitem_set.all()
        cart_items = order.get_cart_items
    else:
        items = []
        order = {'get_cart_items':0, 'get_cart_total': 0}
        cart_items = order['get_cart_total']
    context = {'items': items, 'order':order, 'cart_items': cart_items, 'shipping':False}
    return render(request, "store/summary.html", context)


def checkout(request):
    if request.user.is_authenticated:
        traveller = request.user.traveller
        order, created = Order.objects.get_or_create(traveller=traveller, complete=False)
        items = order.orderitem_set.all()
        cart_items = order.get_cart_items
    else:
        items = []
        order = {'get_cart_items':0, 'get_cart_total': 0}
        cart_items = order['get_cart_total']
    context = {'items': items, 'order':order, 'cart_items':cart_items, 'shipping':False}
    return render(request, "store/checkout.html", context)


def update_item(request):
    data = json.loads(request.body)
    flight_id = data['productId']
    action = data['action']
    print(flight_id)
    print(action)
    
    traveller = request.user.traveller
    flight = Flight.objects.get(id=flight_id)
    order, created = Order.objects.get_or_create(traveller=traveller, complete=False)
    order_item, created = OrderItem.objects.get_or_create(order=order, flight=flight)

    if action == 'add':
        order_item.quantity += 1
    elif action == 'remove':
        order_item.quantity -= 1

    order_item.save()

    if order_item.quantity <= 0:
        order_item.delete()

    return JsonResponse('Item was added', safe=False)


def process_order(request):
    transaction_id = datetime.datetime.now().timestamp()
    data = json.loads(request.body)

    if request.user.is_authenticated:
        traveller = request.user.traveller
        order, created = Order.objects.get_or_create(traveller=traveller, complete=False)
        total = float(data['form']['total'])
        order.transaction_id = transaction_id

        if total == order.get_cart_total:
            order.complete = True
        order.save()

        if order.shipping == True:
            ShippingAddress.objects.create(
                traveller=traveller,
                order=order,
                address=data['shipping']['address'],
                city=data['shipping']['city'],
                state=data['shipping']['state'],
                zipcode=data['shipping']['zipcode']
            )

    else: print('User is not logged in')
    return JsonResponse('Payment completed!..',safe=False)

class FlightDetail(DetailView):
    template_name = "store/flight_detail.html"
    model = Flight
    context_object_name = "flight"
