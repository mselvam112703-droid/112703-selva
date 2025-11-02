from django.forms import ModelForm
from taskapp import models
class demoform(ModelForm):
  class Meta:
    model = models.ver
    fields='__all__'