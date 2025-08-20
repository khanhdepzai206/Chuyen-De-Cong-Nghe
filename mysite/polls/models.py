from django.db import models

class Person(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Fruit(models.Model):
    name = models.CharField(primary_key=True, max_length=100)

    def __str__(self):
        return self.name

class ShirtSize(models.Model):
    SMALL = 'S'
    MEDIUM = 'M'
    LARGE = 'L'
    SHIRT_SIZES = [
        (SMALL, 'Small'),
        (MEDIUM, 'Medium'),
        (LARGE, 'Large'),
    ]
    name = models.CharField(max_length=30)
    shirt_size = models.CharField(max_length=1, choices=SHIRT_SIZES)

    def __str__(self):
        return f"{self.name} ({self.get_shirt_size_display()})"

class Runner(models.Model):
    class MedalType(models.TextChoices):
        GOLD = 'G', 'Gold'
        SILVER = 'S', 'Silver'
        BRONZE = 'B', 'Bronze'

    name = models.CharField(max_length=30)
    medal = models.CharField(max_length=1, choices=MedalType.choices)

    def __str__(self):
        return f"{self.name} - {self.get_medal_display()}"
