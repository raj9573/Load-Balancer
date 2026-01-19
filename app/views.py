from django.shortcuts import render

# Create your views here.

from rest_framework.views import  APIView
from rest_framework.response import Response

# class Test(APIView):
#     def get(self,request):

#         return Response(
#             {
#                 "Hello"
#             }
#         )


import socket,os 
from django.http import JsonResponse

class Test(APIView):
    def get(self,request):

        return Response({
            "server": socket.gethostname(),
            "port": request.get_port(),
            "pid": os.getpid()
        })