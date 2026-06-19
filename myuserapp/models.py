from django.db import models

# Create your models here.

class student(models.Model):
    name=models.CharField(max_length=20,blank=False)
    mobile=models.CharField(max_length=10,blank=False)
    email=models.EmailField(blank=False,default="abc@gmail.com")
    address=models.CharField(blank=False)

    def __str__(self):
      return self.name