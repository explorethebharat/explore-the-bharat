
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('arunachal-pradesh/', views.arunachal, name='arunachal'),


    path('himachal-pradesh/', views.himachal, name='himachal'),
    
]
