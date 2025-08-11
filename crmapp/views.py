from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .forms import Signupform,AddingRecordForm
from .models import Product
# Create your views here.
def home(request):
    product = Product.objects.all()
    if request.method=='POST':
        username =  request.POST['first_name']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'you sucessfully logged in')
            return redirect('home')
            
        else:
            messages.success(request, 'you have error in logging')
            return redirect('home')
    else:

        return render(request, 'home.html', {'product':product})
    


def logout_user(request):

    logout(request)
    messages.success(request, 'you have been logged out')
    return redirect('home')
def register(request):
    if request.method == 'POST':
        form = Signupform(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            user = authenticate(request,username=username,password = password)
            login(request,user)
            messages.success(request, 'You have successfully registered')
            return redirect('home')
    else:
        form = Signupform()
    return render(request, 'register.html', {'form':form})
def record(request,pk):
    if request.user.is_authenticated:
        record = Product.objects.get(id=pk)
        return render(request, 'records.html', {'record':record})
    else:
        messages.success(request, 'You have been logged in to view that page...')
        return redirect('home')
def delete(request, pk):
    if request.user.is_authenticated:
        item = Product.objects.get(id = pk)
        item.delete()
        messages.success(request, 'Record  deleted successfully .....')
        return redirect('home')
    else:
        messages.success(request, 'you must be logged in to delete the record of product')

def add_record(request):
    form = AddingRecordForm(request.POST  or None)
    if request.user.is_authenticated:

        if request.method == 'POST':


            if form.is_valid():
                form.save()
                messages.success(request, 'Record have been added.....')
                return redirect('home')
        return render(request, 'add_record.html', {'form':form})
    else:
            messages.success(request, 'You must be login to add that record .....')
        
            return redirect('home')
    
def update_record(request, pk):
    if request.user.is_authenticated:
        record = Product.objects.get(id = pk)
        form = AddingRecordForm(request.POST or None, instance = record)
        if form.is_valid():
            form.save()
            messages.success(request, 'Record have been updated..')
            return redirect('home')
        return render(request, 'update_record.html', {'form':form})
    else:
        messages.success(request, 'You have been logged in to update record...')
        return redirect('home')
    

        


