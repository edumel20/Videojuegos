from django.db import models

class Game(models.Model):
    title = models.CharField(max_length=256, )
    slug = models.SlugField(unique=True, blank=False)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.title
