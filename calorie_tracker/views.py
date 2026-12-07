from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import FoodForm
from .models import Food


def index(request):
    form = FoodForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Food added to today's log.")
        return redirect("calorie_tracker-home")

    today = timezone.localdate()
    foods = Food.objects.order_by("-created_at")
    total_calories = (
        foods.filter(created_at__date=today).aggregate(total=Sum("food_calorie"))[
            "total"
        ]
        or 0
    )
    return render(
        request,
        "index.html",
        {
            "form": form,
            "foods": foods,
            "total_calories": total_calories,
            "today": today,
        },
    )


@require_POST
def delete_food(request, food_id):
    food = get_object_or_404(Food, pk=food_id)
    food.delete()
    messages.success(request, "Food entry removed.")
    return redirect("calorie_tracker-home")


@require_POST
def reset_day(request):
    Food.objects.filter(created_at__date=timezone.localdate()).delete()
    messages.success(request, "Today's calorie log has been reset.")
    return redirect("calorie_tracker-home")

def update_food(request, food_id):
    food = get_object_or_404(Food, pk=food_id)
    
    if request.method == "POST":
        food.food_name = request.POST.get("food_name")
        food.food_calorie = request.POST.get("food_calorie")
        food.save()
        return redirect("calorie_tracker-home")

    context = {"food": food}
    return render(request, "update_food.html", context)


