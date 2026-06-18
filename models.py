from django.db import models

class demotable(models.Model):
    name = models.CharField(max_length=225)
    age = models.IntegerField()


class Photo(models.Model):
    name=models.CharField(max_length=255,null=True)
    price=models.IntegerField(null=True)
    image = models.ImageField(upload_to='photos/')

class addtocard(models.Model):
    cid=models.IntegerField()
    name=models.CharField(max_length=255,null=True)
    price=models.IntegerField(null=True)

