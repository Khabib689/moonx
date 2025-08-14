from django.shortcuts import render
from .models import Inson

def insonlar_royxati(request):
     insonlar = Inson.object.all()
     context = {
          'insonlar':insonlar
     }

     return render(request, 'home.html')

