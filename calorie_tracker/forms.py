from django import forms

from .models import Food


class FoodForm(forms.ModelForm):
    food_calorie = forms.IntegerField(min_value=0, label="Calories")

    class Meta:
        model = Food
        fields = ["food_name", "food_calorie"]
        labels = {"food_name": "Food"}
