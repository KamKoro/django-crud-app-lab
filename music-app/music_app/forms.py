"""
Django forms for the music-app application.

This module contains all the form classes for handling user input
for creating and updating music data.
"""
from django import forms
from .models import Artist, Song, Album


class ArtistForm(forms.ModelForm):
    """Form for creating and updating Artist instances."""
    class Meta:
        """Meta options for ArtistForm."""
        model = Artist
        fields = ['name', 'bio', 'country', 'birth_date']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
            'bio': forms.Textarea(attrs={'rows': 4}),
        }


class SongForm(forms.ModelForm):
    """Form for creating and updating Song instances."""
    class Meta:
        """Meta options for SongForm."""
        model = Song
        fields = ['title', 'artist', 'album', 'duration', 'track_number',
                  'genre', 'lyrics', 'audio_file']
        widgets = {
            'duration': forms.TimeInput(attrs={'type': 'time'}),
            'lyrics': forms.Textarea(attrs={'rows': 6}),
        }


class AlbumForm(forms.ModelForm):
    """Form for creating and updating Album instances."""
    class Meta:
        """Meta options for AlbumForm."""
        model = Album
        fields = ['title', 'artist', 'release_date', 'genre', 'cover_image']
        widgets = {
            'release_date': forms.DateInput(attrs={'type': 'date'}),
        }
