from django.urls import path
from . import views
urlpatterns =[
    path('response/',views.response),
    path('html/',views.temp),
    path('task1/',views.step),
     path('task2/',views.temp),

]