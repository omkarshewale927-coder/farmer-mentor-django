from django.urls import path 
from . import views

urlpatterns = [
    path('',views.Home,name='Home'),
    path('mentors/',views.mentors,name='mentors'),
    path('schemes/',views.schemes,name='schemes'),
    path('workers/',views.workers,name='workers'),
    path('contact/',views.contact,name='contact'),
    
    #Authentication
    path('login/',views.user_login,name='login'),
    path('register/',views.register,name='register'),
    path('logout/',views.user_logout,name='logout'),
    
]
