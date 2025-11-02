from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def response(request):
    return HttpResponse("hello, this is my app")


def temp(request):
    return render(request,'index.html')



def step(request):
    return render(request,'task1.html')

def temp(request):

    a=[6,5,4,3]
    b=[2,2,2,0]
    return render(request,'task2.html',{"a":a,"b":b,})