from django.db import models


class Ish(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    direct = models.TextField(null=True, blank=True),

    def __str__(self):
        return self.name
#asdf
