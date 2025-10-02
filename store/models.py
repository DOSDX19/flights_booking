from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Traveller(models.Model):
    user = models.OneToOneField(User,on_delete= models.CASCADE, null=True, blank= True)
    name = models.CharField(max_length=200, null= True)
    email = models.CharField(max_length=200, null = True)

    def __str__(self):
        return self.name
    
class Flight(models.Model):
    name = models.CharField(max_length=200)
    price = models.FloatField()
    date = models.DateTimeField(default=None)
    # digital = models.BooleanField(default=False, null= True, blank=True )
    image = models.ImageField(null=True, blank=True)

    @property
    def image_url(self):
        try:
            url = self.image.url
        except:
            url = 'static\images\placeholder.png'
        
        return url
    

    def __str__(self):
        return self.name
    

class Order(models.Model):
    traveller = models.ForeignKey(Traveller, on_delete=models.SET_NULL, null=True, blank=True)
    date_orderd = models.DateTimeField(auto_now_add=True)
    complete = models.BooleanField(default=False)
    transaction_id = models.CharField(max_length=100, null=True)

    @property
    def shipping(self):
        shipping = False
        for item in self.orderitem_set.all():
            if item.flight.digital == False:
                shipping = True

        return shipping

    @property
    def get_cart_total(self):
        cart_items = self.orderitem_set.all()
        cart_total = sum([item.get_total for item in cart_items])
        return cart_total
    
    @property
    def get_cart_items(self):
        cart_items = self.orderitem_set.all()
        total = sum([item.quantity for item in cart_items])
        return total


    def __str__(self):
        return f'{self.id}'
    

class OrderItem(models.Model):
    flight = models.ForeignKey(Flight, on_delete=models.SET_NULL, null= True)
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null= True)
    quantity = models.IntegerField(default=0, null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)
    
    @property
    def get_total(self):
        return self.quantity * self.flight.price


# class ShippingAddress(models.Model):
#     traveller = models.ForeignKey(Traveller, on_delete=models.SET_NULL, null=True, blank=True)
#     order = models.ForeignKey(Order, on_delete=models.SET_NULL, null= True)
#     address = models.CharField(max_length=200, null=False)
#     city = models.CharField(max_length=200, null=False)
#     state = models.CharField(max_length=200, null=False)
#     zipcode = models.CharField(max_length=200, null=False)
#     date_added = models.DateTimeField(auto_now_add=True)


#     def __str__(self):
#         return self.address