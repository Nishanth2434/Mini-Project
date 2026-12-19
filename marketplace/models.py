from django.db import models
from django.contrib.auth.models import User
class Category(models.Model):
 name=models.CharField(max_length=70,unique=True)
 icon=models.CharField(max_length=8,default='✦')
 def __str__(self):return self.name
class Provider(models.Model):
 owner=models.OneToOneField(User,on_delete=models.CASCADE,related_name='provider_profile')
 category=models.ForeignKey(Category,on_delete=models.PROTECT)
 business_name=models.CharField(max_length=130)
 city=models.CharField(max_length=90)
 area=models.CharField(max_length=100)
 description=models.TextField()
 phone=models.CharField(max_length=20)
 hourly_rate=models.PositiveIntegerField(default=300)
 years_experience=models.PositiveSmallIntegerField(default=1)
 verified=models.BooleanField(default=False)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self):return self.business_name
class Booking(models.Model):
 STATUS=[('pending','Pending'),('accepted','Accepted'),('completed','Completed'),('cancelled','Cancelled')]
 customer=models.ForeignKey(User,on_delete=models.CASCADE,related_name='bookings')
 provider=models.ForeignKey(Provider,on_delete=models.CASCADE,related_name='bookings')
 requested_date=models.DateField()
 address=models.CharField(max_length=255)
 notes=models.TextField(blank=True)
 status=models.CharField(max_length=12,choices=STATUS,default='pending')
 created_at=models.DateTimeField(auto_now_add=True)
class Review(models.Model):
 customer=models.ForeignKey(User,on_delete=models.CASCADE)
 provider=models.ForeignKey(Provider,on_delete=models.CASCADE,related_name='reviews')
 booking=models.OneToOneField(Booking,on_delete=models.CASCADE)
 rating=models.PositiveSmallIntegerField()
 comment=models.TextField(blank=True)
 created_at=models.DateTimeField(auto_now_add=True)
 class Meta:constraints=[models.CheckConstraint(condition=models.Q(rating__gte=1, rating__lte=5),name='rating_1_5')]
