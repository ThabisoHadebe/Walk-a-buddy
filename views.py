from django.shortcuts import render

def login_view(request):
    return render(request, 'walkabuddy/login.html')

def home(request):
    return render(request, 'walkabuddy/home.html')

def request_buddy(request):
    return render(request, 'walkabuddy/request.html')

def buddies(request):
    buddies_list = [
        {"name": "Kabelo", "rating": 4.8},
        {"name": "Neo", "rating": 4.5},
        {"name": "Thabo", "rating": 4.9},
    ]
    return render(request, 'walkabuddy/buddies.html', {"buddies": buddies_list})

def tracking(request):
    return render(request, 'walkabuddy/tracking.html')

def rating(request):
    return render(request, 'walkabuddy/rating.html')