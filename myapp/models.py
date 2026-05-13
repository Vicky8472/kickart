# Create your models here.
from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class Shoe(models.Model):
    CATEGORY_CHOICES = [
        ('Sports', 'Sports'),
        ('Sneakers', 'Sneakers'),
        ('Casual', 'Casual'),
        ('Boots', 'Boots'),
    ]
    
    shoe_name = models.CharField(max_length=255)
    shoe_desc = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.CharField(max_length=255)  # Will store the image path (local or URL)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    url = models.URLField(max_length=255)
    
    def __str__(self):
        return self.shoe_name





class Admin(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=255)  # longer to store hashed passwords

    def __str__(self):
        return self.username

class Users(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=255)  # longer to store hashed passwords
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username