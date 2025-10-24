"""
Django models for the music-app application.

This module contains the core database models for managing music data:
Artist, Album, and Song with their relationships.
"""
from django.db import models


class Artist(models.Model):
    """Model representing a music artist."""
    name = models.CharField(max_length=200, unique=True)
    bio = models.TextField(blank=True)
    country = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        """Meta options for Artist model."""
        ordering = ['name']

    def __str__(self):
        """String representation of Artist."""
        return str(self.name)


class Album(models.Model):
    """Model representing a music album."""
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE,
                              related_name='albums')
    release_date = models.DateField()
    genre = models.CharField(max_length=100, blank=True)
    cover_image = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        """Meta options for Album model."""
        ordering = ['-release_date', 'title']
        unique_together = ['title', 'artist']

    def __str__(self):
        """String representation of Album."""
        return f"{self.title} by {self.artist.name}"


class Song(models.Model):
    """Model representing a music song."""
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE,
                              related_name='songs')
    album = models.ForeignKey(Album, on_delete=models.CASCADE,
                             related_name='songs', null=True, blank=True)
    duration = models.DurationField()  # Duration in minutes:seconds
    track_number = models.PositiveIntegerField(null=True, blank=True)
    genre = models.CharField(max_length=100, blank=True)
    lyrics = models.TextField(blank=True)
    audio_file = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        """Meta options for Song model."""
        ordering = ['album', 'track_number', 'title']
        unique_together = ['title', 'artist']

    def __str__(self):
        """String representation of Song."""
        return f"{self.title} by {self.artist.name}"
