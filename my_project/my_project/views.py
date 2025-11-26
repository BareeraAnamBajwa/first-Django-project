from django.http import HttpResponse
from django.shortcuts import render

def company(request):
    # return HttpResponse("New company")
    return render(request, "home.html")

def staff(request):
    return HttpResponse("Hiring new staff")