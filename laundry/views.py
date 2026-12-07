
from django.shortcuts import render, redirect, get_object_or_404

from .models import (
    laundry_service,
    LaundryOrder,
    OrderItem,
    Staff,
    Feedback
)

from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
    PasswordChangeForm
)

from django.contrib.auth import (
    login,
    logout,
    update_session_auth_hash
)

from django.contrib.auth.decorators import login_required

from .forms import (
    LaundryOrderForm,
    OrderItemForm,
    UserProfileForm,
    FeedbackForm
)


# HOME PAGE
def home(request):

    services = laundry_service.objects.filter(is_avalable=True)

    return render(request, 'home.html', {
        'services': services
    })


# CUSTOMER REGISTRATION
def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('home')

    else:

        form = UserCreationForm()

    return render(request, 'register.html', {
        'form': form
    })


# USER LOGIN
def user_login(request):

    if request.method == 'POST':

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            # ALL USERS REDIRECT TO HOME PAGE
            return redirect('home')

    else:

        form = AuthenticationForm()

    return render(request, 'login.html', {
        'form': form
    })


# USER LOGOUT
def user_logout(request):

    if request.method == 'POST':

        logout(request)

    return redirect('home')


# CREATE LAUNDRY ORDER
@login_required
def create_order(request):

    if request.method == 'POST':

        form = LaundryOrderForm(request.POST)

        if form.is_valid():

            order = form.save(commit=False)

            order.customer = request.user

            order.save()

            return redirect('add_order_item', order_id=order.id)

    else:

        form = LaundryOrderForm()

    return render(request, 'create_order.html', {
        'form': form
    })


# CUSTOMER MY ORDERS
@login_required
def my_orders(request):

    orders = LaundryOrder.objects.filter(
        customer=request.user
    ).order_by('-created_at')

    return render(request, 'my_orders.html', {
        'orders': orders
    })


# ADD ORDER ITEMS
@login_required
def add_order_item(request, order_id):

    order = get_object_or_404(
        LaundryOrder,
        id=order_id,
        customer=request.user
    )

    if request.method == 'POST':

        form = OrderItemForm(request.POST)

        if form.is_valid():

            item = form.save(commit=False)

            item.order = order

            item.save()

            return redirect('add_order_item', order_id=order.id)

    else:

        form = OrderItemForm()

    items = OrderItem.objects.filter(order=order)

    total_amount = 0

    for item in items:

        item.subtotal = item.quantity * item.service.price

        total_amount += item.subtotal

    return render(request, 'add_order_item.html', {
        'form': form,
        'order': order,
        'items': items,
        'total_amount': total_amount
    })


# ORDER SUMMARY
@login_required
def order_summary(request, order_id):

    order = get_object_or_404(
        LaundryOrder,
        id=order_id,
        customer=request.user
    )

    items = OrderItem.objects.filter(order=order)

    total_amount = 0

    for item in items:

        item.subtotal = item.quantity * item.service.price

        total_amount += item.subtotal

    # ORDER TRACKING STEPS
    status_steps = []

    current_index = next(
        (
            index
            for index, (value, label) in enumerate(LaundryOrder.STATUS_CHOICES)
            if value == order.status
        ),
        0
    )

    for index, (value, label) in enumerate(LaundryOrder.STATUS_CHOICES):

        status_steps.append({
            'value': value,
            'label': label,
            'completed': index < current_index,
            'current': index == current_index
        })

    return render(request, 'order_summary.html', {
        'order': order,
        'items': items,
        'total_amount': total_amount,
        'status_steps': status_steps
    })


# DELETE ORDER ITEM
@login_required
def delete_order_item(request, order_id, item_id):

    order = get_object_or_404(
        LaundryOrder,
        id=order_id,
        customer=request.user
    )

    item = get_object_or_404(
        OrderItem,
        id=item_id,
        order=order
    )

    if request.method == 'POST':

        item.delete()

    return redirect('add_order_item', order_id=order.id)


# CONFIRM ORDER
@login_required
def confirm_order(request, order_id):

    order = get_object_or_404(
        LaundryOrder,
        id=order_id,
        customer=request.user
    )

    if request.method == 'POST':

        items = OrderItem.objects.filter(order=order)

        if items.exists():

            order.status = 'Scheduled'

            order.save()

            return redirect('order_summary', order_id=order.id)

    return redirect('add_order_item', order_id=order.id)


# STAFF DASHBOARD
@login_required
def staff_dashboard(request):

    staff = get_object_or_404(
        Staff,
        user=request.user
    )

    orders = LaundryOrder.objects.filter(
        assigned_staff=staff
    ).order_by('-created_at')

    return render(request, 'staff_dashboard.html', {
        'staff': staff,
        'orders': orders,
        'status_choices': LaundryOrder.STATUS_CHOICES
    })


# STAFF UPDATE ORDER STATUS
@login_required
def update_order_status(request, order_id):

    staff = get_object_or_404(
        Staff,
        user=request.user
    )

    order = get_object_or_404(
        LaundryOrder,
        id=order_id,
        assigned_staff=staff
    )

    if request.method == 'POST':

        new_status = request.POST.get('status')

        valid_statuses = [
            choice[0] for choice in LaundryOrder.STATUS_CHOICES
        ]

        if new_status in valid_statuses:

            order.status = new_status

            order.save()

    return redirect('staff_dashboard')


# CUSTOMER PROFILE
@login_required
def customer_profile(request):

    if request.method == 'POST':

        form = UserProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            return redirect('customer_profile')

    else:

        form = UserProfileForm(
            instance=request.user
        )

    return render(request, 'customer_profile.html', {
        'form': form
    })


# CUSTOMER CHANGE PASSWORD
@login_required
def change_password(request):

    if request.method == 'POST':

        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(request, user)

            return redirect('change_password')

    else:

        form = PasswordChangeForm(request.user)

    return render(request, 'change_password.html', {
        'form': form
    })


# CUSTOMER ORDER CANCELLATION
@login_required
def cancel_order(request, order_id):

    order = get_object_or_404(
        LaundryOrder,
        id=order_id,
        customer=request.user
    )

    if request.method == 'POST':

        if order.status in ['Placed', 'Scheduled']:

            reason = request.POST.get(
                'cancellation_reason',
                ''
            ).strip()

            if reason:

                order.status = 'Cancelled'

                order.cancellation_reason = reason

                order.save()

    return redirect('my_orders')


# CUSTOMER FEEDBACK
@login_required
def add_feedback(request, order_id):

    order = get_object_or_404(
        LaundryOrder,
        id=order_id,
        customer=request.user,
        status='Delivered'
    )

    if Feedback.objects.filter(order=order).exists():

        return redirect('my_orders')

    if request.method == 'POST':

        form = FeedbackForm(request.POST)

        if form.is_valid():

            feedback = form.save(commit=False)

            feedback.order = order

            feedback.save()

            return redirect('my_orders')

    else:

        form = FeedbackForm()

    return render(request, 'add_feedback.html', {
        'form': form,
        'order': order
    })


# CUSTOMER DASHBOARD
@login_required
def customer_dashboard(request):

    orders = LaundryOrder.objects.filter(
        customer=request.user
    )

    total_orders = orders.count()

    pending_orders = orders.filter(
        status__in=[
            'Placed',
            'Scheduled',
            'Collected',
            'Washing',
            'Drying',
            'Ironing',
            'Ready',
            'Out'
        ]
    ).count()

    completed_orders = orders.filter(
        status='Delivered'
    ).count()

    cancelled_orders = orders.filter(
        status='Cancelled'
    ).count()

    recent_orders = orders.order_by('-created_at')[:5]

    return render(request, 'customer_dashboard.html', {
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
        'cancelled_orders': cancelled_orders,
        'recent_orders': recent_orders
    })
