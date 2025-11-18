from rest_framework import status
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.validators import ValidationError
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly, AllowAny
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

from movie_app.models import Movie, Review, StreamPlatform
from movie_app.api.serializers import MovieSerializer, ReviewSerializer, StreamPlatformSerializer
from movie_app.api.permissions import IsAdminUserOrReadOnly, IsReviewUserOrReadOnly
from movie_app.api.throttling import MovieDetailThrottle, ReviewDetailThrottle,StreamDetailThrottle
from movie_app.api.pagination import MovieListPagination, StreamListPagination

class MovieList(generics.ListCreateAPIView):
    queryset=Movie.objects.all()
    serializer_class=MovieSerializer
    permission_classes=[AllowAny]
    throttle_classes=[UserRateThrottle,AnonRateThrottle]
    pagination_class=MovieListPagination
    filter_backends=[filters.SearchFilter]
    search_fields=['title','platform__name']

class MovieDetails(generics.RetrieveUpdateDestroyAPIView):
    queryset=Movie.objects.all()
    serializer_class=MovieSerializer
    permission_classes=[IsAdminUserOrReadOnly]
    throttle_classes=[MovieDetailThrottle]

class StreamPlatformList(generics.ListCreateAPIView):
    queryset=StreamPlatform.objects.all()
    serializer_class=StreamPlatformSerializer
    permission_classes=[IsAuthenticated]
    throttle_classes=[UserRateThrottle]
    pagination_class=StreamListPagination
    filter_backends=[filters.OrderingFilter]
    Ordering_filter='__all'

class StreamPlatformDetails(generics.RetrieveUpdateDestroyAPIView):
    queryset=StreamPlatform.objects.all()
    serializer_class=StreamPlatformSerializer
    permission_classes=[IsAdminUserOrReadOnly]
    throttle_classes=[StreamDetailThrottle]

class ReviewList(generics.ListAPIView):
    # movie=Review.objects.all()
    serializer_class=ReviewSerializer
    permission_classes=[IsAuthenticated]
    throttle_classes=[UserRateThrottle]
    filter_backends=[DjangoFilterBackend]
    filterset_fields=['review_user__username','active']

    def get_queryset(self):
        pk=self.kwargs['pk']
        movie=Movie.objects.get(pk=pk)
        return Review.objects.filter(movie=movie)
    

class ReviewCreate(generics.CreateAPIView):
    serializer_class=ReviewSerializer
    permission_classes=[IsAuthenticated]
    throttle_classes=[UserRateThrottle]

    def perform_create(self, serializer):
        pk=self.kwargs['pk']
        movie=Movie.objects.get(pk=pk)

        review_user=self.request.user
        review_queryset=Review.objects.filter(movie=movie, review_user=review_user)

        if review_queryset.exists():
            raise ValidationError({'error':'You have already reviewed this movie'})
        
        if movie.no_of_rating==0:
            movie.avg_rating+=serializer.validated_data['rating']
        else:
            movie.avg_rating=(movie.avg_rating+serializer.validated_data['rating'])/2

        movie.no_of_rating+=1
        
        movie.save()        
        serializer.save(movie=movie, review_user=review_user)
                    

class ReviewDetails(generics.RetrieveUpdateDestroyAPIView):
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    permission_classes=[IsReviewUserOrReadOnly]
    throttle_classes=[ReviewDetailThrottle]
