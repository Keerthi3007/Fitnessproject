from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.utils import timezone

from .models import Meal, Workout, Progress, TrackedMeal
# Add this at the top of views.py if not present
from django.shortcuts import render


# ------------------- Auth Views -------------------

from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect('signup')

        # Create the user
        user = User.objects.create_user(username=username, email=email, password=password)

        # Send welcome email
        send_mail(
            '👋 Welcome to Fitness Tracker!',
            f'Hi {username}, thanks for signing up. Let’s crush your fitness goals! 💪',
            'yourcnewid@gmail.com',   # Make sure this matches your email host settings
            [email],
            fail_silently=False,
        )

        messages.success(request, "Account created successfully. Please log in.")
        return redirect('login')
    return render(request, 'fitness/signup.html')


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'fitness/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('home')

# ------------------- Main Pages -------------------

def home(request):
    return render(request, 'fitness/home.html')


@login_required
def meal_view(request):
    meals = Meal.objects.all()
    total_calories = sum(meal.calories for meal in meals)
    return render(request, 'fitness/meal.html', {
        'meals': meals,
        'total_calories': total_calories
    })


@login_required
def workout_view(request):
    workouts = Workout.objects.all()
    return render(request, 'fitness/workout.html', {'workouts': workouts})


@login_required
def progress_view(request):
    if request.method == 'POST':
        date = request.POST['date']
        weight = float(request.POST['weight'])
        goal_weight = float(request.POST.get('goal_weight', 0))
        Progress.objects.create(user=request.user, date=date, weight=weight, goal_weight=goal_weight)

    entries = Progress.objects.filter(user=request.user).order_by('date')
    dates = [entry.date.strftime('%Y-%m-%d') for entry in entries]
    weights = [entry.weight for entry in entries]

    initial_weight = entries.first().weight if entries else None
    latest_weight = entries.last().weight if entries else None
    weight_change = round(latest_weight - initial_weight, 1) if initial_weight and latest_weight else None
    goal_weight = entries.last().goal_weight if entries and entries.last().goal_weight else None

    goal_message = None
    if goal_weight:
        if latest_weight > goal_weight:
            goal_message = "You're above your goal. Keep going!"
        else:
            goal_message = "Congrats! You've hit your goal!"

    return render(request, 'fitness/progress.html', {
        'weights': entries,
        'dates': dates,
        'weights_data': weights,
        'initial_weight': initial_weight,
        'latest_weight': latest_weight,
        'weight_change': weight_change,
        'goal_weight': goal_weight,
        'goal_message': goal_message,
    })


from django.shortcuts import render
from .models import Meal, TrackedMeal
import random

def get_recommendations(meal_type, calorie_limit, count=6):
    return list(Meal.objects.filter(meal_type=meal_type, calories__lte=calorie_limit).order_by('?')[:count].values())

def meals_view(request):
    user_weight = 70  # 🔁 Replace with dynamic user weight logic
    calorie_limit = int(user_weight * 25)  # Basic estimation

    predicted_breakfasts = get_recommendations('Breakfast', calorie_limit)
    predicted_lunches = get_recommendations('Lunch', calorie_limit)
    predicted_dinners = get_recommendations('Dinner', calorie_limit)

    all_meals = Meal.objects.all()
    tracked = TrackedMeal.objects.filter(user=request.user, date=timezone.now().date())

    total_calories = sum([item.meal.calories for item in tracked])
    limit = 2000  # daily goal

    context = {
        'meals': all_meals,
        'tracked': tracked,
        'total_calories': total_calories,
        'limit': limit,
        'predicted_breakfasts': predicted_breakfasts,
        'predicted_lunches': predicted_lunches,
        'predicted_dinners': predicted_dinners,
    }

    return render(request, 'meals.html', context)