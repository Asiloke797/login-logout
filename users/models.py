from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

username_validator = RegexValidator(regex=r'[A-Z]{3}[0-9]{2}[A-Z]{3}[0-9]{3}$', message="ABT24CCS014 formatda username kiriting")
email_validator = RegexValidator(regex=r'^[a-zA-Z0-9_.+-]+@acharya.ac.uz$', message="Faqat Acharya emailni kiriting.")


class CustomUser(AbstractUser):
    username = models.CharField(max_length=11, unique=True, validators=[username_validator])
    email = models.EmailField(unique=True, validators=[email_validator])
    is_active = models.BooleanField(default=False)


    def __str__(self):
        return self.username
