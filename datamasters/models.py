from django.db import models

class MyModel(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class iot_project(models.Model):
    humidity = models.FloatField()
    date = models.DateTimeField()

    def __str__(self):
        return f"{self.date}: {self.humidity}"


