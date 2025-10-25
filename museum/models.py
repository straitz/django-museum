from django.db import models

class Exhibit(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    #image = models.ImageField(upload_to='exhibits/', blank=True, null=True)

    def __str__(self):
        return self.name
