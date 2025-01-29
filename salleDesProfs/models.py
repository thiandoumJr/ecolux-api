from django.db import models
from django.core.exceptions import ValidationError
from datetime import datetime
from django.contrib.postgres.fields import ArrayField
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from django.core.files.storage import default_storage
from recherches.models import (ProfilProfesseur)
