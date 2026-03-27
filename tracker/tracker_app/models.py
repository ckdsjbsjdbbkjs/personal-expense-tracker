from django.db import models

# Create your models here.
class Tracker(models.Model):
    category = models.CharField(max_length = 100)
    amount = models.IntegerField()
    item = models.CharField(max_length=100)
    updated_at = models.DateField()
    
    def __str__(self):
        return self.category