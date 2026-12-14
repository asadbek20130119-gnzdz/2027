
from django.urls import path
from .views import home, profile, edit, test

urlpatterns = [
    path('', home),
    path('profile/<str:username>/', profile),
    path('edit/<int:ad>/', edit),
    path('test/', test),
    path('new-page/', test, name='new_page'),
]




