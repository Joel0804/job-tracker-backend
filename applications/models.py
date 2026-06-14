from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Application(models.Model):
    user = models.ForeignKey(User,
        on_delete=models.CASCADE,
        related_name='applications'
    )
    company_name =  models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)
    website = models.URLField(max_length=250) 
    
    class Status(models.TextChoices):
        PROCESSING = 'PROCESSING', ('In Progress')
        COMPLETED = 'COMPLETED', ('Completed')
        CANCELLED = 'CANCELLED', ('Cancelled')
        
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PROCESSING
    )
    
    def __str__(self):
        return self.company_name