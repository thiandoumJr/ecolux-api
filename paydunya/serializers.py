from rest_framework import serializers
from .models import PaydunyaPaymentModel

class PaydunyaPaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaydunyaPaymentModel
        fields = ['response_code', 'response_text', 'token', 'client_name', 'client_phone', 'client_mail', 'total_amount', 'mode_prod', 'receipt_url', 'created']