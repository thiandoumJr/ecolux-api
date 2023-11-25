from django.contrib import admin
from paydunyaAPI.models import (PaydunyaPaymentModel, Pass)

# Register your models here.
admin.site.register(PaydunyaPaymentModel)
admin.site.register(Pass)