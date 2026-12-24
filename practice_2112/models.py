from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    phone = models.CharField(max_length=13)
    age = models.PositiveIntegerField(null=True, blank=True)




class Category(models.Model):
    name = models.CharField(max_length=130)

    def __str__(self):
        return self.name


class Authors(models.Model):
    full_name = models.CharField(max_length=130)
    age = models.PositiveIntegerField()



class Book(models.Model):
    title = models.CharField(max_length=130)
    caption = models.TextField()
    author = models.ForeignKey(Authors, on_delete=models.CASCADE, related_name='book')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='book')
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title



class Sharing(models.Model):
    STATUS = [
        ('available', 'available'),
        ('unavailable', 'unavailbale')
    ]
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='sharing')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='sharing')
    start_date = models.DateField()
    end_date = models.DateField()
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=120, choices=STATUS, default='available')
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.user} - {self.book}'
    