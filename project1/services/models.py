from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    description = models.TextField()
    price = models.FloatField()
    # image = models.ImageField(upload_to='services/')

    class Meta:
        db_table = 'services'

