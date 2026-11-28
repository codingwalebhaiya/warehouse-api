from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your user models here
class User(AbstractUser):
    # user roles as ADMIN, AUDITOR, TECHNICIAN
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        AUDITOR = "AUDITOR", "Auditor"
        TECHNICIAN = "TECHNICIAN", "Technician"

    # user role field with choices as ADMIN, AUDITOR, TECHNICIAN and default value as TECHNICIAN
    role = models.CharField(
        max_length = 20,
        choices = Role.choices,
        default = Role.TECHNICIAN
    )

    # str method to return username as string
    def __str__(self):
        return f"{self.username} - ({self.role})"

    

#   ---------- important notes for learners ----------
# What does this accomplish?
# Field	Purpose
# username	Login identity inherited from Django
# password	Secure hashed password inherited from Django
# email	User email
# is_active	Enable/disable access
# is_staff	Access Django admin
# role	Warehouse permissions

# We are not building authentication from scratch. Django already handles password hashing, authentication, sessions and account infrastructure.