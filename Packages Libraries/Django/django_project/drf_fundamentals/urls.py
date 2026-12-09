from django.urls import path

from . import views

app_name = 'drf_fundamentals'

urlpatterns = [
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
]
