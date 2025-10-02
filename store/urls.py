from django.urls import path
from . import views
urlpatterns = [
    path('',views.flights, name = 'flights'),
    path('summary/',views.summary, name = 'summary'),
    path('checkout/',views.checkout, name = 'checkout'),
    path('flight-detail/<int:pk>',views.FlightDetail.as_view(), name = 'flight-detail'),

    path('update-item/',views.update_item, name = 'update-item'),
    path('process-order/',views.process_order, name = 'process-order'),
]