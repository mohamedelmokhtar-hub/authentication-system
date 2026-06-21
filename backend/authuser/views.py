from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .serializers import Userserializer,taskserializer
from .models import Task
from .permissions import IsAuthor

from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view,action
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.authtoken.models import Token


@api_view(['POST'])
def register_user(request):
        user=request.data
        if User.objects.filter(username=user.get('username')).exists():
            return Response({"message":"username already exits"},status=status.HTTP_400_BAD_REQUEST)
        serializer=Userserializer(data=user)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Created succussfull"},status=status.HTTP_202_ACCEPTED)
@api_view(['GET'])
def listUsers(request):
    if request.method!='GET':
        return Response({"message":"Only GET request"},status=status.HTTP_400_BAD_REQUEST)
    users=User.objects.all()
    serializer=Userserializer(users,many=True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)

class Login(APIView):
    def post(self,request):
        username=request.data.get('username')
        password=request.data.get('password')
        if not username or not password:
            return Response({"error": "Please provide both username and password"}, status=status.HTTP_400_BAD_REQUEST)
        user=authenticate(username=username,password=password)
        if not user:
            return Response({"error": "Invalid username or password"}, status=status.HTTP_401_UNAUTHORIZED)
        token,_= Token.objects.get_or_create(user=user)
        return Response({
            "token": token.key,
            "message": "Login successful!"
        }, status=status.HTTP_200_OK)

class Profile(APIView):
    permission_classes=[IsAuthenticated]
    def get(self, request):
        return Response({
            "username": request.user.username,
            "tasks":list(request.user.Tasks.all().values())
        })

class add_task(APIView):
    permission_classes=[IsAuthenticated]
    def post(self,request):
        serializer=taskserializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response({'message':'created succussfuly'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class logout(APIView):
    permission_classes=[IsAuthenticated]
    def post(self, request):
        request.user.auth_token.delete()
        return Response({
            "message": "Logged out successfully"
        })

class tasks(ModelViewSet):
    queryset=Task.objects.all()
    serializer_class=taskserializer
    permission_classes=[IsAuthenticated,IsAuthor]
    def get_queryset(self):
        return Task.objects.filter(author=self.request.user)
    
    @action(detail=False,methods=['get'])
    def completed(self,request):
        tasks=Task.objects.filter(comleted=True)
        serializer=self.get_serializer(tasks,many=True)
        return Response(serializer.data)
        