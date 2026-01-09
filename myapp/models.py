from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class contactform(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    number=models.CharField(max_length=10)
    message=models.TextField()

class Product(models.Model):
    image=models.ImageField(upload_to='products')
    Name=models.CharField(max_length=100)
    price=models.CharField(max_length=100)

class indexes(models.Model):
    images=models.ImageField(upload_to='Indexing')
    name=models.CharField(max_length=100)
    price=models.CharField(max_length=100)

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,default=1)
    fname = models.CharField(max_length=50)
    lname = models.CharField(max_length=50)
    bio = models.TextField()
    email = models.EmailField()
    birthdate = models.DateField(blank=True, null=True)
    contact = models.CharField(max_length=10)
    gender = models.CharField(max_length=20)
    address = models.TextField()

    def str(self): 
        return f"{self.fname,self.lname,self.email}"


# payment

class Book(models.Model):
    name = models.CharField(max_length=100)
    phone =models.CharField(max_length=10,null=True)
    email = models.EmailField(max_length=25)
    # modelselection = models.CharField(max_length=20)
    amount = models.CharField(max_length=5)
    message = models.TextField()
    order_id = models.CharField(max_length=100, blank=True)
    paid = models.BooleanField(default=False)
    razorpay_payment_id = models.CharField(max_length=100, blank=True)

    def str(self):
        if self.paid == True:
            return self.name + " paid"
        else:
            return self.name + " not paid"
        



