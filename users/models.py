from django.db import models
import uuid
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone

# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self, user_email, password=None, user_name=None, **extra_fields):
        if not user_email:
            raise ValueError("Users must have an email")
        email = self.normalize_email(user_email)
        user = self.model(user_email=email, user_name=user_name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, user_email, password=None, user_name=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(user_email=user_email, password=password, user_name=user_name, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    user_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user_name = models.CharField(max_length=150, null=True, blank=True)
    user_email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    last_update = models.DateTimeField(auto_now=True)
    create_on = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = "user_email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.user_email
