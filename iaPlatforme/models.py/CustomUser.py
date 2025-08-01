
from mongoengine import Document, EmbeddedDocument, fields
from django.contrib.auth.models import AbstractUser
from datetime import datetime
import uuid

class CustomUser(AbstractUser):
    """Utilisateur personnalisé utilisant le système d'auth Django"""
    phone = fields.StringField(max_length=20, blank=True)
    company = fields.StringField(max_length=200, blank=True)
    company_type = fields.StringField(max_length=100, blank=True)
    address = fields.StringField(max_length=500, blank=True)
    created_at = fields.DateTimeField(default=datetime.now)
    is_client = fields.BooleanField(default=True)
    is_agency = fields.BooleanField(default=False)