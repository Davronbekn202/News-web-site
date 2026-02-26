from django.db import models
from django.db.models import CharField,BooleanField,TextField,DateTimeField,ImageField
# Create your models here.
class Lite(models.Model):
    title = CharField(max_length=300)
    description = TextField()
    is_active = BooleanField(default=True)
    date = DateTimeField(auto_now_add=True)
    photo = ImageField(upload_to='photo/', blank=True, null=True)