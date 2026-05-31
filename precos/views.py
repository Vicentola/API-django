from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

import requests

# Create your views here.
@api_view(['GET'])
def get_precos(request):

    """
    vai ver os precos da API externa e vai retornar os dados e a data 
    informada pela API externa.
    parametro e ?data=2026-05-31

    """
    data = request.GET.get('data', None) # pega a data da URL

    if not data:
        return Response({"erro": "o parametro data e obrigatorio! ex: ?data=2026-05-31"}, 
                        status=status.HTTP_400_BAD_REQUEST
                        )
        
    try:
        response = requests.get('https://testedefensoriapr.pythonanywhere.com/precos', timeout=5) 
        response.raise_for_status() # Verifica se a resposta foi bem-sucedida
        precos = response.json()
        
        return Response({"data": data, "precos": precos}, status=status.HTTP_200_OK)

    except requests.exceptions.RequestException:
        return Response({"erro": "erro ao acessar a API externa. tente noovamente depois. "}, 
                        status=status.HTTP_503_SERVICE_UNAVAILABLE)
        
