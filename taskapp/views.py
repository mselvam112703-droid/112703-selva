from django.shortcuts import render,redirect
from .forms import *
from.models import *
# Create your views here.


def formsshow(request):
       form = demoform() 
       if request.method == 'POST':
            form = demoform(request.POST)
            if form.is_valid():
                form.save()
         
       return render(request,'get.html',{"form":form})

def passdata(request):
     details={
          'products':ver.objects.all()
     }
     return render( request,"update.html",details)

def deletevalues(request,id):
     deletevalues=ver.objects.get(id=id)
     deletevalues.delete()
     return redirect ("/task/data/")



def updatevalues(request,id):
    values=ver.objects.get(id=id)

    update={"form":demoform(instance=values)}
    if request.method=='POST':
        add=demoform(request.POST,instance=values)
        if add.is_valid():
            add.save()
            return redirect("/task/data/")
    return render(request,"form.html",update)