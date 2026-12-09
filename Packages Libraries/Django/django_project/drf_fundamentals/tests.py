from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token

from .models import Book


class BookApiTests(APITestCase):
    collection_url = '/drf-fundamentals/books/'
    class_based_collection_url = '/drf-fundamentals/books/class-based/'
    generic_collection_url = '/drf-fundamentals/books/generic/'
    token_url = '/drf-fundamentals/auth/token/'

    def authenticate_user(self):
        user = get_user_model().objects.create_user(
            username='learner',
            password='test-password',
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')
        return user

    def create_book(self, **overrides):
        values = {
            'title': 'Django Basics',
            'author': 'A. Learner',
            'description': 'A beginner-friendly guide.',
        }
        values.update(overrides)
        return Book.objects.create(**values)

    def test_create_and_list_books(self):
        response = self.client.post(
            self.collection_url,
            {
                'title': 'Django Basics',
                'author': 'A. Learner',
                'description': 'A beginner-friendly guide.',
            },
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['title'], 'Django Basics')
        self.assertIn('created_at', response.data)

        response = self.client.get(self.collection_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_detail_update_partial_update_and_delete(self):
        book = self.create_book()
        detail_url = f'{self.collection_url}{book.pk}/'

        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['id'], book.pk)

        response = self.client.put(
            detail_url,
            {
                'title': 'Updated title',
                'author': 'A. Learner',
                'description': 'Updated description.',
            },
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Updated title')

        response = self.client.patch(
            detail_url,
            {'title': 'Patched title'},
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Patched title')
        self.assertEqual(response.data['author'], 'A. Learner')

        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Book.objects.filter(pk=book.pk).exists())

    def test_invalid_input_returns_serializer_errors(self):
        response = self.client.post(
            self.collection_url,
            {'author': 'A. Learner'},
            format='json',
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('title', response.data)
        self.assertEqual(Book.objects.count(), 0)

    def test_missing_book_returns_404(self):
        response = self.client.get(f'{self.collection_url}999/')
        self.assertEqual(response.status_code, 404)

    def test_unsupported_method_returns_405(self):
        response = self.client.delete(self.collection_url)
        self.assertEqual(response.status_code, 405)

    def test_class_based_views_support_book_crud(self):
        self.authenticate_user()

        response = self.client.post(
            self.class_based_collection_url,
            {
                'title': 'Class-based DRF',
                'author': 'A. Learner',
                'description': 'An APIView example.',
            },
            format='json',
        )
        self.assertEqual(response.status_code, 201)
        book_id = response.data['id']
        detail_url = f'{self.class_based_collection_url}{book_id}/'

        response = self.client.get(self.class_based_collection_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

        response = self.client.put(
            detail_url,
            {
                'title': 'Updated with APIView',
                'author': 'A. Learner',
                'description': 'Replaced description.',
            },
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Updated with APIView')

        response = self.client.patch(
            detail_url,
            {'title': 'Patched with APIView'},
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['author'], 'A. Learner')

        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Book.objects.filter(pk=book_id).exists())

    def test_class_based_views_return_validation_errors_and_404(self):
        self.authenticate_user()

        response = self.client.post(
            self.class_based_collection_url,
            {'author': 'A. Learner'},
            format='json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('title', response.data)

        response = self.client.get(f'{self.class_based_collection_url}999/')
        self.assertEqual(response.status_code, 404)

    def test_generic_views_support_book_crud(self):
        self.authenticate_user()

        response = self.client.post(
            self.generic_collection_url,
            {
                'title': 'Generic views',
                'author': 'A. Learner',
                'description': 'A generic view example.',
            },
            format='json',
        )
        self.assertEqual(response.status_code, 201)
        book_id = response.data['id']
        detail_url = f'{self.generic_collection_url}{book_id}/'

        response = self.client.get(self.generic_collection_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['id'], book_id)

        response = self.client.put(
            detail_url,
            {
                'title': 'Replaced with generic view',
                'author': 'A. Learner',
                'description': 'Replaced description.',
            },
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Replaced with generic view')

        response = self.client.patch(
            detail_url,
            {'title': 'Updated with generic view'},
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Updated with generic view')
        self.assertEqual(response.data['author'], 'A. Learner')

        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Book.objects.filter(pk=book_id).exists())

    def test_generic_views_return_validation_errors_and_404(self):
        self.authenticate_user()

        response = self.client.post(
            self.generic_collection_url,
            {'author': 'A. Learner'},
            format='json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('title', response.data)

        response = self.client.get(f'{self.generic_collection_url}999/')
        self.assertEqual(response.status_code, 404)

    def test_class_based_and_generic_views_require_authentication(self):
        response = self.client.get(self.collection_url)
        self.assertEqual(response.status_code, 200)

        response = self.client.get(self.class_based_collection_url)
        self.assertEqual(response.status_code, 401)

        response = self.client.get(self.generic_collection_url)
        self.assertEqual(response.status_code, 401)

    def test_token_endpoint_issues_token_for_valid_credentials(self):
        user = get_user_model().objects.create_user(
            username='learner',
            password='test-password',
        )

        response = self.client.post(
            self.token_url,
            {'username': 'learner', 'password': 'test-password'},
            format='json',
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['token'], Token.objects.get(user=user).key)
