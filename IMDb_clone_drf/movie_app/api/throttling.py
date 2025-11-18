from rest_framework import throttling

class StreamDetailThrottle(throttling.ScopedRateThrottle):
    scope='stream-detail'

class MovieDetailThrottle(throttling.ScopedRateThrottle):
    scope='movie-detail'

class ReviewDetailThrottle(throttling.ScopedRateThrottle):
    scope='review-detail'
