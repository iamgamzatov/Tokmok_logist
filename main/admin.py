from django.contrib import admin
from .models import Status, Client, Parcel

admin.site.register(Status)
admin.site.register(Client)
admin.site.register(Parcel)