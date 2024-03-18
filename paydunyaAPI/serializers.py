from rest_framework import serializers
from paydunyaAPI.models import PaydunyaPaymentModel, Pass, PaydunyaIPNModel
from recherches.serializers import PaysSerializer

class PassSerializer(serializers.ModelSerializer):
    pays_pay_and_pass = PaysSerializer(label='pays_pay_and_pass', many=True, read_only=True, required=False)
    class Meta:
        model = Pass
        fields = "__all__"


class PaydunyaPaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaydunyaPaymentModel
        fields = ['response_code', 'response_text', 'token', 'client_name', 'client_phone', 'client_mail', 'total_amount', 'mode_prod', 'receipt_url', 'created']


class PaydunyaIPNSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaydunyaIPNModel
        fields = ['response_code', 'response_text', 'token', 'client_name', 'client_phone', 'client_mail', 'total_amount', 'mode_prod', 'receipt_url', 'created']