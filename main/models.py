from django.db import models
from django.contrib.auth.models import User
import random
import string

class Status(models.Model):
    
    name_status = models.CharField(max_length=100)

    def __str__(self):
        return self.name_status

def generate_client_code():
    while True:
        generate_code = f"KG-{random.randint(0, 999):03d}"
        if not Client.objects.filter(client_code=generate_code).exists():
            return generate_code


class Client(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100, unique=True)
    client_code = models.CharField(max_length=100, unique=True, default=generate_client_code)
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip()

class Parcel(models.Model):
    track_code = models.CharField(max_length=100)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    cnt = models.IntegerField()
    ves = models.FloatField(null=True, blank=True)
    arrival_date = models.DateTimeField(auto_now_add=True)
    issue_date = models.DateTimeField(null=True, blank=True)
    price = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.track_code