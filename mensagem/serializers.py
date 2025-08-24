from rest_framework import serializers
from .models import Mensagem

class MensagemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mensagem
        fields = ['nome', 'comunidade', 'mensagem']  # Certifique-se de que esses campos estão aqui
