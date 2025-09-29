from django.contrib import admin
from .models import Workout, Meal, Progress
from django.db import models

admin.site.register(Workout)
admin.site.register(Meal)
admin.site.register(Progress)
image = models.ImageField(upload_to='workouts/', blank=True, null=True)







