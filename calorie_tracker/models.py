from django.db import models

# Create your models here.
class Food(models.Model):
    food_name = models.CharField(max_length=100)
    food_calorie = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.food_name} {self.food_calorie}"