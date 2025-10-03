from django.db import models

class Book(models.Model):
    name = models.TextField()
    author = models.CharField(max_length=50)
    published_date = models.DateField(auto_now=True)

    def __str__(self):
        return self.name

