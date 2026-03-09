from django.db import models
class Lite(models.Model):
    title = models.CharField(max_length=300)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    date = models.DateTimeField(auto_now_add=True)
    photo = models.ImageField(upload_to='photo/', blank=True, null=True)

    def __str__(self):
        return self.title