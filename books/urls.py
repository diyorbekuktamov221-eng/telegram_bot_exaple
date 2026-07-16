from .views import BookListApiView,CarListAPIView, PersonListAPIView
from django.urls import path
urlpatterns = [
    path('kitoblar/', BookListApiView.as_view(),name='barcha_kitoblar'),
path('cars/', CarListAPIView.as_view(), name='barcha_cars'),
    path('people/', PersonListAPIView.as_view(), name='barcha_people'),

]