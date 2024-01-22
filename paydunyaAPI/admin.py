from django.contrib import admin
from paydunyaAPI.models import (PaydunyaPaymentModel, Pass, PaydunyaIPNModel)

# Register your models here.
admin.site.register(PaydunyaPaymentModel)
admin.site.register(Pass)
admin.site.register(PaydunyaIPNModel)