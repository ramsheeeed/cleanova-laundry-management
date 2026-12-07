from django.db import models
from django.contrib.auth.models import User

# Create your models here.


# laundry servies
class laundry_service(models.Model):

    name = models.CharField(max_length=200)
    descriptions= models.TextField()
    price= models.DecimalField(max_digits=8, decimal_places=2)
    is_avalable= models.BooleanField(default=True)

    def __str__(self):
        return self.name    


# Laundry Orders
class LaundryOrder(models.Model):

    STATUS_CHOICES = [
        ('Placed', 'Order Placed'),
        ('Scheduled', 'Pickup Scheduled'),
        ('Collected', 'Clothes Collected'),
        ('Washing', 'Washing'),
        ('Drying', 'Drying'),
        ('Ironing', 'Ironing'),
        ('Ready', 'Ready for Delivery'),
        ('Out', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(User, on_delete=   models.CASCADE)

    assigned_staff = models.ForeignKey(
    'Staff',
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='assigned_orders'
)

    pickup_date = models.DateField()
    pickup_time = models.TimeField()
    address = models.TextField()

    status = models.CharField(
    max_length=100,
    choices=STATUS_CHOICES,
    default='Placed'
    ) 

    cancellation_reason = models.TextField(
    blank=True,
    null=True
    )
    created_at = models.DateTimeField(auto_now_add= True)

    def __str__(self):
        return f'order {self.id}'

# Order Items
class OrderItem(models.Model):

    order = models.ForeignKey(
        LaundryOrder,
        on_delete=models.CASCADE
    )

    service = models.ForeignKey(
        laundry_service,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.service.name


# Staff Details
class Staff(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name


# Customer Feedback
class Feedback(models.Model):

    order = models.OneToOneField(
        LaundryOrder,
        on_delete=models.CASCADE
    )

    rating = models.PositiveSmallIntegerField(
        choices=[
            (1, '1 Star'),
            (2, '2 Stars'),
            (3, '3 Stars'),
            (4, '4 Stars'),
            (5, '5 Stars'),
        ]
    )

    comment = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Feedback for Order #{self.order.id}'