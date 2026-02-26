from django.shortcuts import render
from .models import Lite
# Create your views here.
def home(request):
    info = Lite.objects.all()
    taking = {
        'news':info
    }
    return render(request,'main.html',taking)
