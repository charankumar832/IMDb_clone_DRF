from django.urls import path
from movie_app.api.views import MovieList,MovieDetails, ReviewList, ReviewCreate, ReviewDetails,StreamPlatformList,StreamPlatformDetails

urlpatterns = [
    path('list/', MovieList.as_view(), name='movie-list'),
    path('list/<int:pk>/', MovieDetails.as_view(), name='movie-details'),
    path('stream/', StreamPlatformList.as_view(), name='stream-list'),
    path('stream/<int:pk>/', StreamPlatformDetails.as_view(), name='stream-details'),
    path('review/<int:pk>/', ReviewDetails.as_view(), name='review-details'),
    path('<int:pk>/review/', ReviewList.as_view(), name='review-list'),
    path('<int:pk>/review-create/', ReviewCreate.as_view(),name='review-create'),
]
