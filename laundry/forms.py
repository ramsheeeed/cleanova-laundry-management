from django import forms
from .models import LaundryOrder, OrderItem, laundry_service, Feedback
from django.contrib.auth.models import User


# Laundry Order Form
class LaundryOrderForm(forms.ModelForm):

    class Meta:
        model = LaundryOrder

        fields = [
            'pickup_date',
            'pickup_time',
            'address'
        ]

        widgets = {
            'pickup_date': forms.DateInput(attrs={'type': 'date'}),
            'pickup_time': forms.TimeInput(attrs={'type': 'time'}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }


# Order Item Form
class OrderItemForm(forms.ModelForm):

    class Meta:
        model = OrderItem

        fields = ['service', 'quantity']

        widgets = {
            'quantity': forms.NumberInput(attrs={
                'min': 1,
                'placeholder': 'Enter quantity'
            }),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields['service'].queryset = laundry_service.objects.filter(
            is_avalable=True
        )





# Customer Profile Form

class UserProfileForm(forms.ModelForm):

    class Meta:

        model = User

        fields = [
            'first_name',
            'last_name',
            'email'
        ]

        widgets = {

            'first_name': forms.TextInput(
                attrs={'placeholder': 'Enter First Name'}
            ),

            'last_name': forms.TextInput(
                attrs={'placeholder': 'Enter Last Name'}
            ),

            'email': forms.EmailInput(
                attrs={'placeholder': 'Enter Email Address'}
            ),

        }

# Customer Feedback Form

class FeedbackForm(forms.ModelForm):

    class Meta:

        model = Feedback

        fields = [
            'rating',
            'comment'
        ]

        widgets = {

            'rating': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'comment': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Write your feedback here...'
                }
            ),

        }