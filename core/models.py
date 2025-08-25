from django.db import models

# Create your models here.
from django.db import models


class Breed(models.Model):
    name = models.CharField(max_length=200)
    intro = models.CharField(max_length=200)

