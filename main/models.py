from django.db import models
from django.utils.text import slugify
# Create your models here.

class Gender(models.TextChoices):
    MALE = 'male','Male'
    FEMALE = 'female','Female'

class Profession(models.TextChoices):
    MATH = 'math','Math'
    ENG = 'english','English'
    RUS = 'russian','Russian'




class Univer(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=555,unique=True)
    is_active = models.BooleanField(default=True)
    def save(self, *args, **kwargs):
      
        slug = slugify(self.name)
        num = 1

        while Univer.objects.filter(slug=slug).exists():    
            slug = f"{slugify(self.name)}-{num}"
            num += 1

        self.slug = slug
        return super().save(*args, **kwargs)
    def __str__(self):
        return self.name
    

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    phone = models.PositiveBigIntegerField()
    gender = models.CharField(choices=Gender)
    univer = models.ForeignKey(Univer,on_delete=models.CASCADE)
    profession = models.CharField(choices=Profession)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name
    

class Student(models.Model):
    name = models.CharField(max_length=100)
    phone = models.PositiveBigIntegerField()
    gender = models.CharField(choices=Gender)
    univer = models.ForeignKey(Univer,on_delete=models.CASCADE)
    course = models.CharField(max_length=150)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name