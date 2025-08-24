from django.urls import path
from . import views

urlpatterns = [
    path('enviar-mensagem/', views.enviar_mensagem, name='enviar_mensagem'),
    path('listar-mensagens/', views.listar_mensagens, name='listar_mensagens'),  # Nova URL para listar mensagens
]
