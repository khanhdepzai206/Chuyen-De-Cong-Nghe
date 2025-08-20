from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .models import Person

def hello(request):
    people = Person.objects.all()
    return HttpResponse("<br>".join([f"{p.first_name} {p.last_name}" for p in people]))
