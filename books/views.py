from django.shortcuts import render
from rest_framework import generics
from  .serializers import BookListSerializer
from .models import Book
from books.models import Book
from .models import Book, Car, Person
from .serializers import CarSerializer, PersonSerializer

# Create your views here.


class BookListApiView(generics.ListAPIView):    
    serializer_class = BookListSerializer
    queryset = Book.objects.all()

class CarListAPIView(generics.ListAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

class PersonListAPIView(generics.ListAPIView):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer