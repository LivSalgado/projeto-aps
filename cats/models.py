from django.db import models

class Shelter(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=300)
    phone_number = models.CharField(max_length=20)
    owner_name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Cat(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    breed = models.CharField(max_length=100)
    coat = models.CharField(max_length=100)
    age = models.IntegerField()
    shelter = models.ForeignKey(Shelter, on_delete=models.CASCADE, related_name='cats')

    def __str__(self):
        return self.name
