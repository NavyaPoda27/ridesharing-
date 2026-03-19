from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models
from django.conf import settings

class Profile(models.Model):

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    college_email = models.EmailField()

    bike_name = models.CharField(max_length=100)

    mileage = models.FloatField()

    def __str__(self):
        return self.user.username


def validate_college_email(value):
    if not value.endswith('@svecw.edu.in'):
        raise ValidationError("Only @svecw.edu.in email allowed")


class User(AbstractUser):

    email = models.EmailField(unique=True, validators=[validate_college_email])

    phone = models.CharField(max_length=15)

    bike_model = models.CharField(max_length=100)

    mileage = models.FloatField()

    REQUIRED_FIELDS = ['email', 'phone', 'bike_model', 'mileage']

    def __str__(self):
        return self.username

# Create your models here.
