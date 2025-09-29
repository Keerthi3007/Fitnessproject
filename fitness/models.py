from django.db import models
from django.contrib.auth.models import User

from django.db import models

class Workout(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in seconds")
    image = models.ImageField(upload_to='workouts/', blank=True, null=True)

    def __str__(self):
        return self.name


    
    
# models.py
from django.db import models

class Meal(models.Model):
    name = models.CharField(max_length=100)
    meal_type = models.CharField(max_length=50)  # like 'Breakfast', 'Lunch'
    calories = models.IntegerField()
    image = models.ImageField(upload_to='meals/', blank=True, null=True)

    def __str__(self):
        return self.name



from django.contrib.auth.models import User

class Progress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    weight = models.FloatField()
    goal_weight = models.FloatField(null=True, blank=True)


from django.db import models

class WeightEntry(models.Model):
    date = models.DateField()
    weight = models.FloatField()

    def __str__(self):
        return f"{self.date}: {self.weight} kg"


class TrackedMeal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    date = models.DateField()

    def __str__(self):
        return f"{self.user.username} - {self.meal.name} - {self.date}"