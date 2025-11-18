from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User

class StreamPlatform(models.Model):
    name=models.CharField(max_length=20)
    about=models.CharField(max_length=200)
    website=models.URLField(max_length=200)
    
    def __str__(self):
        return self.name

class Movie(models.Model):
    title=models.CharField(max_length=20)
    storyline=models.CharField(max_length=200)
    platform=models.ForeignKey(StreamPlatform, on_delete=models.CASCADE, related_name='movies')
    avg_rating=models.FloatField(default=0)
    no_of_rating=models.IntegerField(default=0)
    active=models.BooleanField(default=True)

    def __str__(self):
        return self.title

    
class Review(models.Model):
    review_user=models.ForeignKey(User, on_delete=models.CASCADE)
    movie=models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    rating=models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    description=models.CharField(max_length=200)
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)
    active=models.BooleanField(default=True)

    def __str__(self):
        return str(self.rating)+" | "+self.movie.title+" | "+str(self.movie.avg_rating)
    
