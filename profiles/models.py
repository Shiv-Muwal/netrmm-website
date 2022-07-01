from django.db import models
from django.contrib.auth.models import User
import uuid

# Create your models here.
class Profile(models.Model):
    '''
    Holds user profile data.
    '''
    unique_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    user = models.OneToOneField(User, verbose_name='user', on_delete=models.CASCADE, null=True)
    designation = models.CharField(verbose_name='designation', max_length=50, blank=True)
    bio = models.TextField(verbose_name='bio', blank=True)