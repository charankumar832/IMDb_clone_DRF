from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token

from django.contrib.auth.models import User
from movie_app.models import Movie, Review, StreamPlatform
from movie_app.api.serializers import MovieSerializer, ReviewSerializer, StreamPlatformSerializer

class StreamPlatformTestCase(APITestCase):

    def setUp(self):
        self.user=User.objects.create_user(username='username', password='password')
        self.token, created=Token.objects.get_or_create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token '+self.token.key)
        self.stream=StreamPlatform.objects.create(name='Netflix',about='Netflix vedios', website='netflix.com')

    def test_streamlist(self):
        response=self.client.get(reverse('stream-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_streamlist_indiviual(self):
        response=self.client.get(reverse('stream-details', args=(self.stream.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_stream_create(self):
        data={
            'name':'prime',
            'about':'prime vedios',
            'website':'prime.com'
        }

        response=self.client.post(reverse('stream-details', args=(self.stream.id,)),data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_stream_update(self):
        data={
            'name':'prime',
            'about':'prime1',
            'website':'prime.com'
        }
        response=self.client.put(reverse('stream-details', args=(self.stream.id,)),data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_stream_delete(self):
        response=self.client.delete(reverse('stream-details', args=(self.stream.id,)))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

class MovieTestCase(APITestCase):

    def setUp(self):
        self.user=User.objects.create_user(username='username', password='password')
        self.token, created=Token.objects.get_or_create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token '+self.token.key)
        self.stream=StreamPlatform.objects.create(name='Netflix', about='Netflix vedios', website='Netflix.com')
        self.movie=Movie.objects.create(title='Movie_name', storyline='movie story', platform=self.stream, active=True)


    def test_movie_create(self):
        data={
            'title':'movie_name',
            'storyline':'movie good',
            'platform':self.stream.id,
            'active':True
        }
        response=self.client.post(reverse('movie-list'),data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_movie_list(self):
        response=self.client.get(reverse('movie-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_movie_list_indiviual(self):
        response=self.client.get(reverse('movie-details', args=(self.movie.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_movie_update(self):
        data={
            'title':'movie1',
            'storyline':'good',
            'platform':self.stream.id,
            'active':True
        }
        response=self.client.put(reverse('movie-details', args=(self.movie.id,)), data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_movie_delete(self):
        response=self.client.delete(reverse('movie-details', args=(self.movie.id,)))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

class ReviewTestCase(APITestCase):

    def setUp(self):
        self.user=User.objects.create_user(username='username', password='password')
        self.token, created=Token.objects.get_or_create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token '+self.token.key)
        self.stream=StreamPlatform.objects.create(name='netflix', about='netflix vedios', website='netflix.com')
        self.movie=Movie.objects.create(title='movie1', storyline='good', platform=self.stream, active=True)
        self.movie2=Movie.objects.create(title='movie2', storyline='good2', platform=self.stream, active=True)
        self.review=Review.objects.create(review_user=self.user, movie=self.movie2, rating=4, description='good',active=True)
        

    def test_review_create(self):
        data={
            'review_user':self.user.id,
            'movie':self.movie.id,
            'rating':4,
            'description':'good movie',
            'active':True
        }
        response=self.client.post(reverse('review-create', args=(self.movie.id,)),data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_review_list(self):
        response=self.client.get(reverse('review-list', args=(self.movie.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_review_create_unauthorized(self):
        data={
            'review_user':self.user.id,
            'movie':self.movie.id,
            'rating':4,
            'description':'good movie',
            'active':True
        }
        self.client.force_authenticate(user=None)
        response=self.client.post(reverse('review-create', args=(self.movie.id,)),data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_review_list_indiviual(self):
        response=self.client.get(reverse('review-details', args=(self.review.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_review_update(self):
        data={
            'review_user':self.user.id,
            'movie':self.movie2.id,
            'rating':4,
            'description':'good movie',
            'active':True
        }
        response=self.client.put(reverse('review-details', args=(self.review.id,)),data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
                                 

        




        




