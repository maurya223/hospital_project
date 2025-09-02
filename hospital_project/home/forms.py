# home/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class SignupForm(UserCreationForm):
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)
    email = forms.EmailField(required=True)
    profile_picture = forms.ImageField(required=False)
    address_line1 = forms.CharField(required=True)
    city = forms.CharField(required=True)
    state = forms.CharField(required=True)
    pincode = forms.CharField(required=True)

    class Meta:
        model = CustomUser
        fields = [
            'first_name', 'last_name', 'profile_picture',
            'username', 'email', 'password1', 'password2',
            'address_line1', 'city', 'state', 'pincode',
            'user_type'
        ]
