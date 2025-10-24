"""
Django app configuration for the Music App application.

This module contains the app configuration class for the music_app app.
"""
from django.apps import AppConfig


class MusicAppConfig(AppConfig):
    """Configuration for the music_app app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'music_app'
