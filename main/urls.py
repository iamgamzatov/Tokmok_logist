from django.urls import path
from . import views

urlpatterns = [
    path('', views.parcel_list, name='parcel_list'),
    path('login/', views.login_view, name='login'),
    path('log_in/', views.registr_acc, name='registr_acc')
]