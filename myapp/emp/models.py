from django.db import models

# Create your models here.
class Emp(models.Model):
    name=models.CharField(max_length=2000)
    emp_id=models.CharField(max_length=2000)
    phone=models.CharField(max_length=2000)
    address=models.CharField(max_length=2000)
    working=models.BooleanField(default=True)
    department=models.CharField(max_length=10)

class Testimonials(models.Model):
    name=models.CharField(max_length=200)
    testimonial=models.TextField()
    picture=models.ImageField(upload_to='testimonials/')

    def __str__(self):
        return self.testimonial
    
    