from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views

app_name = 'drf_fundamentals'

urlpatterns = [
    path('auth/token/', obtain_auth_token, name='api-token-auth'),
    path('books/', views.book_list, name='book-list'),
    path('books/<int:pk>/', views.book_detail, name='book-detail'),
    path(
        'books/class-based/',
        views.BookListCreateAPIView.as_view(),
        name='class-based-book-list',
    ),
    path(
        'books/class-based/<int:pk>/',
        views.BookDetailAPIView.as_view(),
        name='class-based-book-detail',
    ),
    path(
        'books/generic/',
        views.BookListCreateGenericAPIView.as_view(),
        name='generic-book-list',
    ),
    path(
        'books/generic/<int:pk>/',
        views.BookDetailGenericAPIView.as_view(),
        name='generic-book-detail',
    ),
]
