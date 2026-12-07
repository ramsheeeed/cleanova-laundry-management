from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('create-order/', views.create_order, name='create_order'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('add-order-item/<int:order_id>/', views.add_order_item,name='add_order_item'),
    path('order-summary/<int:order_id>/', views.order_summary, name='order_summary'),
    path('delete-order-item/<int:order_id>/<int:item_id>/', 
         views.delete_order_item, name='delete_order_item'),

         
    path(
    'confirm-order/<int:order_id>/',
    views.confirm_order,
    name='confirm_order'
),

path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel_order'),

path(
    'staff-dashboard/',
    views.staff_dashboard,
    name='staff_dashboard'
),

path(
    'update-order-status/<int:order_id>/',
    views.update_order_status,
    name='update_order_status'
),

path(
    'customer-profile/',
    views.customer_profile,
    name='customer_profile'
),

path('change-password/', views.change_password, name='change_password'),

path(
    'add-feedback/<int:order_id>/',
    views.add_feedback,
    name='add_feedback'
),

path(
    'customer-dashboard/',
    views.customer_dashboard,
    name='customer_dashboard'
),

# Forgot Password

path(
    'password-reset/',
    auth_views.PasswordResetView.as_view(
        template_name='password_reset.html'
    ),
    name='password_reset'
),

path(
    'password-reset/done/',
    auth_views.PasswordResetDoneView.as_view(
        template_name='password_reset_done.html'
    ),
    name='password_reset_done'
),

path(
    'reset/<uidb64>/<token>/',
    auth_views.PasswordResetConfirmView.as_view(
        template_name='password_reset_confirm.html'
    ),
    name='password_reset_confirm'
),

path(
    'reset/done/',
    auth_views.PasswordResetCompleteView.as_view(
        template_name='password_reset_complete.html'
    ),
    name='password_reset_complete'
),



]