from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Trip(models.Model):
     country = models.CharField(max_length=50)
     city = models.CharField(max_length=50)
     description = models.TextField(max_length= 80)
     image = models.ImageField(upload_to="images" , null= True , blank= True)
     start_date = models.DateField( null= True, blank= True)
     end_date = models.DateField(null= True , blank= True)
     def __str__(self):
          return f"{self.country }"
class Note(models.Model):
     trip_type = {
          "fun" : "Fun",
          "food" : "Food" , 
          "beach" : "Beach" , 
          "park"  : "Park",
          
          
     }
    
     
     trip = models.ForeignKey(Trip,on_delete=models.CASCADE)
     title = models.CharField(max_length=55)
     description = models.TextField()
     type = models.CharField(choices= trip_type , null= False)
     rate = models.IntegerField( validators=[MinValueValidator(0),MaxValueValidator(100)] , null= True) 
     def __str__(self):
          return f"{self.title }"