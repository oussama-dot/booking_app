from django import forms
from .models import Trip

class NewTrip(forms.ModelForm):
    class Meta:
        model = Trip
        fields = "__all__"
        