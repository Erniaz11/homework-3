from django.shortcuts import render
from apps.base.models import Settings

def index(request):
    settings = Settings.objects.first()
    return render(request, "index.html", locals())

#kaK
#kuda
#в каком формате

from django.http import HttpResponse

def home(request):
    return HttpResponse("Главная страница")