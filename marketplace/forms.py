from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Provider,Booking,Review
class RegisterForm(UserCreationForm):
 email=forms.EmailField(required=True)
 class Meta(UserCreationForm.Meta):model=User;fields=('username','email','password1','password2')
class ProviderForm(forms.ModelForm):
 class Meta:model=Provider;exclude=('owner','verified')
class BookingForm(forms.ModelForm):
 requested_date=forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
 class Meta:model=Booking;fields=('requested_date','address','notes')
class ReviewForm(forms.ModelForm):
 class Meta:model=Review;fields=('rating','comment')
 def clean_rating(self):
  n=self.cleaned_data['rating']
  if not 1<=n<=5:raise forms.ValidationError('Rating must be between 1 and 5')
  return n
