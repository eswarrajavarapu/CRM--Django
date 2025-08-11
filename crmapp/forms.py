from django.db import models
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User
from .models import Product

# Create your models here.
class Signupform(UserCreationForm):
    email = forms.EmailField(label='', widget = forms.TextInput(attrs={'class':'form-control','placeholder':'enter email address'}))
    first_name = forms.CharField(label='', max_length=100,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'enter first name'}))
    last_name = forms.CharField(label='', max_length = 100, widget = forms.TextInput(attrs={'class':'form-control','placeholder':'enter last name'}))
    
    class Meta:
        model = User
        fields = ('email', 'username', 'first_name', 'last_name', 'password1','password2')

    def __init__(self, *args,**kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['username'].widget.attrs['placeholder'] = 'Enter name'
        self.fields['username'].label = ''

        self.fields['username'].help_text = '<span class="form-text text-muted"><small>Required 150 characters long</small></span>'


        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password1'].widget.attrs['placeholder'] = 'Enter password'
        self.fields['password1'].label = ''

        self.fields['password1'].help_text = '<ul class="form-text text-muted small"><li>Password can\'t be too small</li><li>password can\'t be entirely numeric</li><li>password can\'t be entirely alphabetic</li></span>'
        

        self.fields['password2'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['placeholder'] = 'Enter password'
        self.fields['password2'].label = ''

        self.fields['password2'].help_text = '<ul class="form-text text-muted small"><li>Password can\'t be too small</li><li>password can\'t be entirely numeric</li><li>password can\'t be entirely alphabetic</li><li>password must match tpo password1</span>'

class AddingRecordForm(forms.ModelForm):
    first_name = forms.CharField(required=True, widget =forms.TextInput(attrs={'class':'form-control','placeholder':'Enter first name'}))
    last_name = forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter last name'}))
    created_at =forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter time zone'}))
    email = forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter email'}))
    state = forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter state'}))
    city = forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter city'}))
    address =forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter address'}))
    zipcode = forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter zip code'}))
    phone =forms.CharField(required=True,widget = forms.TextInput(attrs={'class':'form-control','placeholder':'Enter first name'}))
    class Meta:
        model = Product
        exclude= ("user",)
    
    
    
    
    
    
    
    
