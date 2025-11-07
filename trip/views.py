from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Trip , Note
from trip.forms import NewTrip
from django.contrib.auth.forms import UserCreationForm , AuthenticationForm
from django.contrib.auth import login 

# Create your views here.



def welcome_view(request):
    return render(request,"trip/welcome.html")




def dashboard_view(request):
    
    trip = Trip.objects.all()
     
    context = {
        "trip" : trip,
        
    }
    return render(request, "trip/dashboard.html", context)
def add_trip(request):
    if request.method == "POST":
        form = NewTrip(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')  # or any valid URL name
    else:
        form = NewTrip()

    return render(request, "trip/newtrip.html", {"form": form})
    

def register_view(request):
    if request.method == "POST":
        form =UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else: 
        form = UserCreationForm()
    
    
    return render(request, "trip/register.html", {"form": form})
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data = request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("home")
            
    else:
        form = AuthenticationForm()
    return render(request, "trip/login.html", {"form": form})