from django.urls import path
from django.contrib import admin
from django.http import HttpResponse
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('home/', views.home, name='home'),
    path('request/', views.request_buddy, name='request'),
    path('buddies/', views.buddies, name='buddies'),
    path('tracking/', views.tracking, name='tracking'),
    path('rating/', views.rating, name='rating'),
    path('admin/', admin.site.urls),
   # path('', lambda request: HttpResponse("DJANGO IS WORKING")),
]