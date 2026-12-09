from django.urls import path

from . import views

app_name = 'drf_fundamentals'

urlpatterns = [
    path('books/', views.book_list, name='book-list'),
    path('books/<int:pk>/', views.book_detail, name='book-detail'),
]
