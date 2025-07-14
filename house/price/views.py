from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
import pickle
import numpy as np

model, columns = pickle.load(open('bangalore_home_prices_model.pickle', 'rb'))

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials. Please register.'})
    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if not User.objects.filter(username=username).exists():
            User.objects.create_user(username=username, password=password)
            return redirect('login')
        else:
            return render(request, 'register.html', {'error': 'Username already exists'})
    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def index(request):
    if request.method == 'POST':
        sqft = float(request.POST['sqft'])
        bath = int(request.POST['bath'])
        bhk = int(request.POST['bhk'])
        location = request.POST['location']

        x = np.zeros(len(columns))
        if location in columns:
            loc_index = np.where(columns == location)[0][0]
            x[loc_index] = 1
        x[0] = sqft
        x[1] = bath
        x[2] = bhk

        predicted_price = model.predict([x])[0]
        result = round(predicted_price, 2)

        request.session['input_data'] = {
            'sqft': sqft,
            'bath': bath,
            'bhk': bhk,
            'location': location,
            'result': result
        }

        return render(request, 'index.html', {
            'result': result,
            'locations': sorted(columns[3:])
        })

    return render(request, 'index.html', {'locations': sorted(columns[3:])})

@login_required(login_url='login')
def chart(request):
    input_data = request.session.get('input_data')
    if not input_data:
        return redirect('index')
    return render(request, 'chart.html', input_data)
