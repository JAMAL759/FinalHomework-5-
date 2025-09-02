from django.db import models
from django.core.exceptions import ValidationError


# Create your models here.


#all your models should inherit from the models.Model class
class Cars(models.Model):
    name = models.CharField()
    Amount = models.IntegerField()
    car_ready = models.BooleanField(default=False)
 
    DateTimeField = models.DateTimeField()
    
    def save( self ,*args , **kwargs):

        if self.name == '':
            raise ValidationError('Name cannot be empty')
        super().save(*args , **kwargs)
   


