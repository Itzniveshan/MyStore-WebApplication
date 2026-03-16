from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)   
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name 


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True,
    blank=True)
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.IntegerField()
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name