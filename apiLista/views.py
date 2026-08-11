from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status




class PessoaView(APIView):
    def get(self, request):
        pessoa = {
            "idPessoa": 1,
            "nome": "Ana Silva",
            "idade": 30,
            "ativo": True,
            "email": "ana.silva@email.com",
            "telefones": [
                "(37) 99999-1111",
                "(37) 3322-4455"
            ],
            "hobbies": [
                "Leitura",
                "Caminhada",
                "Culinária"
            ]
        }

        return Response(
            pessoa,
            status=status.HTTP_200_OK
        )




class PessoasView(APIView):
    def get(self, request):
        pessoas = {
            "pessoas": [
                {
                    "id": 1,
                    "nome": "Ana Silva",
                    "idade": 28,
                    "email": "ana.silva@email.com",
                    "cidade": "Formiga"
                },
                {
                    "id": 2,
                    "nome": "Carlos Souza",
                    "idade": 34,
                    "email": "carlos.souza@email.com",
                    "cidade": "Belo Horizonte"
                },
                {
                    "id": 3,
                    "nome": "Mariana Oliveira",
                    "idade": 22,
                    "email": "mariana.oliveira@email.com",
                    "cidade": "Divinópolis"
                }
            ]
        }

        return Response(
            pessoas,
            status=status.HTTP_200_OK
        )

