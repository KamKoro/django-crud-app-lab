"""
Django admin configuration for the music-app application.

This module contains all the admin classes for managing music data
through the Django admin interface.
"""
from django.contrib import admin
from .models import Artist, Album, Song


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    """Admin configuration for Artist model."""
    list_display = ['name', 'country', 'birth_date', 'created_at']
    list_filter = ['country', 'created_at']
    search_fields = ['name', 'bio']
    ordering = ['name']


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    """Admin configuration for Album model."""
    list_display = ['title', 'artist', 'release_date', 'genre']
    list_filter = ['release_date', 'genre', 'artist']
    search_fields = ['title', 'artist__name']
    ordering = ['-release_date', 'title']


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    """Admin configuration for Song model."""
    list_display = ['title', 'artist', 'album', 'duration', 'track_number',
                    'genre']
    list_filter = ['genre', 'artist', 'album']
    search_fields = ['title', 'artist__name', 'album__title', 'lyrics']
    ordering = ['album', 'track_number', 'title']


