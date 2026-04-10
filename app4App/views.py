from urllib import request as urllib_request
from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render

# Create your views here.

def index(request):
    context = {}
    template = loader.get_template('index.html');
    return HttpResponse(template.render(context, request));