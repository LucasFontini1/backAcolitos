from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Mensagem
from .serializers import MensagemSerializer

@api_view(['GET'])
def listar_mensagens(request):
    mensagens = Mensagem.objects.all()
    serializer = MensagemSerializer(mensagens, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def enviar_mensagem(request):
    if request.method == 'POST':
        serializer = MensagemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": "sucesso", "message": "Mensagem enviada com sucesso!"}, status=201)
        return Response(serializer.errors, status=400)
