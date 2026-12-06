from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Food


class CalorieTrackerTests(TestCase):
    def test_home_page_shows_today_total_and_all_food_entries(self):
        today_food = Food.objects.create(food_name="Oats", food_calorie=150)
        old_food = Food.objects.create(food_name="Soup", food_calorie=200)
        Food.objects.filter(pk=old_food.pk).update(
            created_at=timezone.now() - timedelta(days=1)
        )

        response = self.client.get(reverse("calorie_tracker-home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Oats")
        self.assertContains(response, "Soup")
        self.assertEqual(response.context["total_calories"], today_food.food_calorie)

    def test_add_food(self):
        response = self.client.post(
            reverse("calorie_tracker-home"),
            {"food_name": "Apple", "food_calorie": 95},
        )

        self.assertRedirects(response, reverse("calorie_tracker-home"))
        self.assertTrue(Food.objects.filter(food_name="Apple", food_calorie=95).exists())

    def test_negative_calories_are_rejected(self):
        response = self.client.post(
            reverse("calorie_tracker-home"),
            {"food_name": "Apple", "food_calorie": -1},
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Food.objects.exists())

    def test_delete_food_entry(self):
        food = Food.objects.create(food_name="Apple", food_calorie=95)

        response = self.client.post(
            reverse("calorie_tracker-delete", args=[food.pk])
        )

        self.assertRedirects(response, reverse("calorie_tracker-home"))
        self.assertFalse(Food.objects.filter(pk=food.pk).exists())

    def test_reset_removes_only_today_entries(self):
        today_food = Food.objects.create(food_name="Oats", food_calorie=150)
        old_food = Food.objects.create(food_name="Soup", food_calorie=200)
        Food.objects.filter(pk=old_food.pk).update(
            created_at=timezone.now() - timedelta(days=1)
        )

        response = self.client.post(reverse("calorie_tracker-reset"))

        self.assertRedirects(response, reverse("calorie_tracker-home"))
        self.assertFalse(Food.objects.filter(pk=today_food.pk).exists())
        self.assertTrue(Food.objects.filter(pk=old_food.pk).exists())
