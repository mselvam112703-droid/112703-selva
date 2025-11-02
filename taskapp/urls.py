from django.urls import path
from . import views
urlpatterns = [
    
    path('form/', views.formsshow),
    path('data/',views.passdata),
    path("delete/<int:id>/",views.deletevalues, name="delete"),
    path("update/<int:id>/",views.updatevalues, name="update"),
]