from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from django.contrib.auth.models import User
from .serializers import Userserializer

@api_view(['POST'])
def register_user(request):
    if request.method=='POST':
        user=request.data
        if User.objects.filter(username=user['username']):
            return Response({"message":"username already exits"},status=status.HTTP_306_RESERVED)
        serializer=Userserializer(data=user)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Created seuccussfull"},status=status.HTTP_202_ACCEPTED)
    return Response({"message":"Only Post request"},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def listUsers(request):
    if request.method!='GET':
        return Response({"message":"Only GET request"},status=status.HTTP_400_BAD_REQUEST)
    users=User.objects.all()
    serializer=Userserializer(users,many=True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)

