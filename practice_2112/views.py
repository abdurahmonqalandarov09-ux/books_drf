from datetime import datetime
from decimal import Decimal, InvalidOperation
from django.contrib.auth import authenticate
from django.db.models import Q
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from django.utils import timezone
from .serializer import *
from .models import *





class RegisterAPIView(APIView):
    serializer_class = RegisterSerializer
    def post(self, request):
        username = request.data.get('username')
        phone = request.data.get('phone')
        age = request.data.get('age')
        password = request.data.get('password')
        password2 = request.data.get('password2')




        if not username or not password or not phone or not age:
            return Response({'error': 'Fill all the blanks'}, status=status.HTTP_400_BAD_REQUEST)
        if password != password2:
            return Response({'error': 'Passwords are unmatching'}, status=status.HTTP_400_BAD_REQUEST)
        if CustomUser.objects.filter(username=username).exists():
            return Response({'error': 'This username already taken'}, status=status.HTTP_400_BAD_REQUEST)
        if CustomUser.objects.filter(phone=phone).exists():
                    return Response({'error': 'This phone number already taken'}, status=status.HTTP_400_BAD_REQUEST)
        user = CustomUser.objects.create_user(
            username=username,
            phone=phone,
            age=age,
            password=password
        )
        if user:
            return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)
        return Response({'error': 'User creating failed'}, status=status.HTTP_400_BAD_REQUEST)




class LoginAPIView(APIView):
    def post(self, request):
        username = request.data.get('username')
        phone = request.data.get('phone')
        password = request.data.get('password')

        if not username or not password or not phone:
                    return Response({'error': 'Fill all the blanks'}, status=status.HTTP_400_BAD_REQUEST)
        user = authenticate(request, username=username, phone=phone, password=password)
        if user is not None:
              refresh = RefreshToken.for_user(user)
              return Response({
                    'access': str(refresh.access_token),
                    'refresh': str(refresh)
              }, status=status.HTTP_200_OK)
        return Response({'error': 'Invalid input'}, status=status.HTTP_400_BAD_REQUEST)



class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = LogoutSerializer

    def post(self, request):
        refresh = request.data.get('refresh')
        if not refresh:
            return Response({'error': 'Refresh token is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh)
            token.blacklist()
        except TokenError:
            return Response({'error': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'User logout successfully'}, status=status.HTTP_200_OK)







class CreateAuthorAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]
    def post(self, request):
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Author added successfully'}, status=status.HTTP_201_CREATED)
        return Response({'error': 'Author adding failed'}, status=status.HTTP_400_BAD_REQUEST)



class ReadAuthorAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        author = Authors.objects.all()
        if not author:
            return Response({'error': 'Authors not found'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = AuthorSerializer(author, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



class UpdateDeleteAuthorAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]
    def put(self, request, id):
        author = Authors.objects.filter(id=id)
        if not author:
            return Response({'error': 'Authors not found'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Author updated successefully'}, status=status.HTTP_200_OK)
        return Response({'error': 'Author failed updating'}, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, requst, id):
        author = Authors.objects.filter(id=id)
        if not author:
            return Response({'error': 'Authors not found'}, status=status.HTTP_400_BAD_REQUEST)
        author.delete()
        return Response({'message': 'Author deleted successfully'}, status=status.HTTP_200_OK)




class BookReadAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        book = Book.objects.all()
        if not book:
            return Response({'error': 'book not found'}, status=status.HTTP_400_BAD_REQUEST)
        serialzer = BookSerializer(book, many=True)
        return Response(serialzer.data, status=status.HTTP_200_OK)


class BookCreateAPIView(APIView):
    permission_classes = [IsAdminUser, IsAuthenticated]
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class BookUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]
    def put(self, request, id):
        book = Book.objects.filter(id=id)
        if not book:
            return Response({'error': 'book not found'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        book = Book.objects.filter(id=id)
        if not book:
            return Response({'error': 'book not found'}, status=status.HTTP_400_BAD_REQUEST)
        book.delete()
        return Response({'message': 'Book deleted successfully'}, status=status.HTTP_200_OK)















        
        
        


        
        


