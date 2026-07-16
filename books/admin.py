from django.contrib import admin
from .models import Book,Car, Person
# Register your models here.
admin.site.register(Book)
admin.site.register(Car)
admin.site.register(Person)