from django.contrib import admin
from .models import laundry_service, LaundryOrder, OrderItem, Staff, Feedback


# Register Laundry Service
admin.site.register(laundry_service)


# Laundry Order Management
@admin.register(LaundryOrder)
class LaundryOrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'pickup_date',
        'status',
        'assigned_staff'
    )

    list_filter = ('status', 'pickup_date')

    list_editable = ('status', 'assigned_staff')


# Register Order Item
admin.site.register(OrderItem)


# Register Staff
admin.site.register(Staff)

# Feedback Admin

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'order',
        'rating',
        'created_at'
    )

    list_filter = ('rating', 'created_at')

    search_fields = ('order__id', 'comment')