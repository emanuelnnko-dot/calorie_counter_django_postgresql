from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="calorie_tracker-home"),
    path("home/", views.index, name="calorie_tracker-home-legacy"),
    path("foods/<int:food_id>/delete/", views.delete_food, name="calorie_tracker-delete"),
    path("reset/", views.reset_day, name="calorie_tracker-reset"),
    path("foods/update/<int:food_id>", views.update_food, name="update_food"),
]