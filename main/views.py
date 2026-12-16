from django.shortcuts import render, redirect
from .models import Parcel, Client
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
import random
import string

@login_required # decorator vhoda

def parcel_list(request):
    
    
    if hasattr(request.user, 'client'):
        user_client = request.user.client
        status_parcel = request.GET.get('status', 'В пути')
        parcels = Parcel.objects.filter(client=user_client, status__name_status=status_parcel)
    else:
        parcels = []

    return render(request, 'main/list.html', {'parcels': parcels} )
    


import re

def registr_acc(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        phone = re.sub(r'[\s()-]', '', request.POST.get('username', '').strip())
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        if not first_name or not last_name:
            return render(request, 'main/new_acc.html', {'error': "Укажите имя и фамилию"})
        if not re.match(r'^(\+996\d{9}|0\d{9})$', phone):
            return render(request, 'main/new_acc.html', {'error': "Неверный формат номера телефона"})
        if len(password) < 6 or password != password2:
            return render(request, 'main/new_acc.html', {'error': "Пароль должен быть от 6 символов и совпадать"})

        if User.objects.filter(username=phone).exists() or Client.objects.filter(phone_number=phone).exists():
            return render(request, 'main/new_acc.html', {'error': "Этот номер телефона уже зарегистрирован"})

        new_user = User.objects.create_user(username=phone, password=password)
        Client.objects.create(
            user=new_user,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone
        )
        login(request, new_user)
        return redirect('parcel_list')

    return render(request, 'main/new_acc.html')

def login_view(request):
    if request.method == 'POST':
        username_input = request.POST.get('username')
        password_input = request.POST.get('password')
        user = authenticate(request, username=username_input, password=password_input)
        if user:
            login(request, user)
            return redirect('parcel_list')
        else:
            return render(request, 'main/login.html', {'error': 'Неверный логин или пароль'} )
    return render(request, 'main/login.html')


