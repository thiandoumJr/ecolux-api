from django.db import models
from django.utils import timezone
from recherches.models import Utilisateur, Niveau

# Create your models here.


class Pass(models.Model):
    PASS_BAIL = 366
    AMOUNT_FCFA = 1000
    AMOUNT_DOLLAR = 4
    PAY_AND_PASS_DELAY = 30
    REPUTATION_PAR_MOIS_PASS = 100
    class Strategy(models.IntegerChoices):
        PASS_SUPPORTER = 1
        PAY_AND_PASS = 2
    strategy = models.IntegerField(blank=False, default=Strategy.PASS_SUPPORTER, choices=Strategy.choices)
    pay_and_pass_delay = models.IntegerField(blank=False, null=False, default=PAY_AND_PASS_DELAY)
    reputation_par_mois_pass = models.IntegerField(blank=False, null=False, default=REPUTATION_PAR_MOIS_PASS)
    niveau_pay_and_pass = models.ManyToManyField(Niveau, blank=True)

class PaydunyaPaymentModel(models.Model):
    response_code = models.CharField(max_length=2, blank=False)
    response_text = models.CharField(max_length=100, blank=False)
    token = models.CharField(max_length=100, blank=False)
    client_name = models.CharField(max_length=100, blank=True, default='')
    client_phone = models.CharField(max_length=15, blank=True, default='')
    client_mail = models.EmailField(blank=True, default='')
    total_amount = models.FloatField(blank=False, default=0.0)
    description = models.CharField(max_length=250, blank=True)
    mode = models.CharField(max_length=4, blank=False)
    receipt_url = models.URLField(blank=False, default='')
    created = models.DateTimeField(auto_now_add=True)
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=False, null=True)

    class Meta:
        ordering = ['created']


class PaydunyaIPNModel(models.Model):
    response_code = models.CharField(max_length=2, blank=False)
    response_text = models.CharField(max_length=100, blank=False)
    token = models.CharField(max_length=100, blank=False)
    client_name = models.CharField(max_length=100, blank=True, default='')
    client_phone = models.CharField(max_length=15, blank=True, default='')
    client_mail = models.EmailField(blank=True, default='')
    total_amount = models.FloatField(blank=False, default=0.0)
    description = models.CharField(max_length=250, blank=True)
    mode = models.CharField(max_length=4, blank=False)
    receipt_url = models.URLField(blank=False, default='')
    created = models.DateTimeField(auto_now_add=True)
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=True, null=True)

    class Meta:
        ordering = ['created']


