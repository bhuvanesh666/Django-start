from django.db import models

class demotable(models.Model):
    name = models.CharField(max_length=225)
    age = models.IntegerField()


  
