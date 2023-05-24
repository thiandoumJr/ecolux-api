from django.db import models
from datetime import datetime

# Create your models here.


class PaydunyaPaymentModel(models.Model):
    response_code = models.CharField(max_length=2, blank=False)
    response_text = models.CharField(max_length=100, blank=False)
    token = models.CharField(max_length=100, blank=False)
    client_name = models.CharField(max_length=100, blank=True, default='')
    client_phone = models.CharField(max_length=15, blank=True, default='')
    client_mail = models.EmailField(blank=True, default='')
    total_amount = models.FloatField(blank=False, default=0.0)
    mode_prod = models.CharField(max_length=4, blank=False)
    receipt_url = models.URLField(blank=False, default='')
    created = models.DateTimeField(blank=False, default=datetime.now())

    class Meta:
        ordering = ['created']


