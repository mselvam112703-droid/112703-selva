from django.forms import ModelForm
from selva import models
class demoform(ModelForm):
  class Meta:
    model = models.ver
    fields='_all_'