"""
Django views for the music-app application.

This module contains all the view functions for handling HTTP requests
including CRUD operations for artists, songs, albums, and user authentication.
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q
from .models import Artist, Album, Song
from .forms import ArtistForm, SongForm, AlbumForm


def home(request):
    """Home page with statistics and recent data."""
    artist_count = Artist.objects.count()
    album_count = Album.objects.count()
    song_count = Song.objects.count()

    recent_artists = Artist.objects.all()[:5]
    recent_songs = Song.objects.select_related('artist', 'album').all()[:5]

    context = {
        'artist_count': artist_count,
        'album_count': album_count,
        'song_count': song_count,
        'recent_artists': recent_artists,
        'recent_songs': recent_songs,
    }
    return render(request, 'musichub/home.html', context)

# Artist CRUD Views
def artist_list(request):
    """List all artists."""
    search_query = request.GET.get('search', '')
    artists = Artist.objects.all()

    if search_query:
        artists = artists.filter(
            Q(name__icontains=search_query) |
            Q(country__icontains=search_query)
        )

    context = {
        'artists': artists,
        'search_query': search_query,
    }
    return render(request, 'musichub/artist_list.html', context)


def artist_detail(request, pk):
    """Show details of a single artist."""
    artist = get_object_or_404(Artist, pk=pk)
    albums = artist.albums.all()
    songs = artist.songs.all()

    context = {
        'artist': artist,
        'albums': albums,
        'songs': songs,
    }
    return render(request, 'musichub/artist_detail.html', context)


@login_required
def artist_create(request):
    """Create a new artist."""
    if request.method == 'POST':
        form = ArtistForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artist created successfully!')
            return redirect('artist_list')
    else:
        form = ArtistForm()

    context = {'form': form, 'title': 'Create Artist'}
    return render(request, 'musichub/artist_form.html', context)


@login_required
def artist_update(request, pk):
    """Update an existing artist."""
    artist = get_object_or_404(Artist, pk=pk)

    if request.method == 'POST':
        form = ArtistForm(request.POST, instance=artist)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artist updated successfully!')
            return redirect('artist_detail', pk=artist.pk)
    else:
        form = ArtistForm(instance=artist)

    context = {'form': form, 'title': 'Update Artist', 'artist': artist}
    return render(request, 'musichub/artist_form.html', context)


@login_required
def artist_delete(request, pk):
    """Delete an artist."""
    artist = get_object_or_404(Artist, pk=pk)

    if request.method == 'POST':
        artist.delete()
        messages.success(request, 'Artist deleted successfully!')
        return redirect('artist_list')

    context = {'artist': artist}
    return render(request, 'musichub/artist_confirm_delete.html', context)

# Song CRUD Views
def song_list(request):
    """List all songs."""
    search_query = request.GET.get('search', '')
    songs = Song.objects.select_related('artist', 'album').all()

    if search_query:
        songs = songs.filter(
            Q(title__icontains=search_query) |
            Q(artist__name__icontains=search_query) |
            Q(album__title__icontains=search_query)
        )

    context = {
        'songs': songs,
        'search_query': search_query,
    }
    return render(request, 'musichub/song_list.html', context)


def song_detail(request, pk):
    """Show details of a single song."""
    song = get_object_or_404(Song, pk=pk)

    context = {
        'song': song,
    }
    return render(request, 'musichub/song_detail.html', context)


@login_required
def song_create(request):
    """Create a new song."""
    if request.method == 'POST':
        form = SongForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Song created successfully!')
            return redirect('song_list')
    else:
        form = SongForm()

    context = {'form': form, 'title': 'Create Song'}
    return render(request, 'musichub/song_form.html', context)


@login_required
def song_update(request, pk):
    """Update an existing song."""
    song = get_object_or_404(Song, pk=pk)

    if request.method == 'POST':
        form = SongForm(request.POST, instance=song)
        if form.is_valid():
            form.save()
            messages.success(request, 'Song updated successfully!')
            return redirect('song_detail', pk=song.pk)
    else:
        form = SongForm(instance=song)

    context = {'form': form, 'title': 'Update Song', 'song': song}
    return render(request, 'musichub/song_form.html', context)


@login_required
def song_delete(request, pk):
    """Delete a song."""
    song = get_object_or_404(Song, pk=pk)

    if request.method == 'POST':
        song.delete()
        messages.success(request, 'Song deleted successfully!')
        return redirect('song_list')

    context = {'song': song}
    return render(request, 'musichub/song_confirm_delete.html', context)

# Album CRUD Views
def album_list(request):
    """List all albums."""
    search_query = request.GET.get('search', '')
    albums = Album.objects.select_related('artist').all()

    if search_query:
        albums = albums.filter(
            Q(title__icontains=search_query) |
            Q(artist__name__icontains=search_query)
        )

    context = {
        'albums': albums,
        'search_query': search_query,
    }
    return render(request, 'musichub/album_list.html', context)


def album_detail(request, pk):
    """Show details of a single album."""
    album = get_object_or_404(Album, pk=pk)
    songs = album.songs.all()

    context = {
        'album': album,
        'songs': songs,
    }
    return render(request, 'musichub/album_detail.html', context)


@login_required
def album_create(request):
    """Create a new album."""
    if request.method == 'POST':
        form = AlbumForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Album created successfully!')
            return redirect('album_list')
    else:
        form = AlbumForm()

    context = {'form': form, 'title': 'Create Album'}
    return render(request, 'musichub/album_form.html', context)


@login_required
def album_update(request, pk):
    """Update an existing album."""
    album = get_object_or_404(Album, pk=pk)

    if request.method == 'POST':
        form = AlbumForm(request.POST, instance=album)
        if form.is_valid():
            form.save()
            messages.success(request, 'Album updated successfully!')
            return redirect('album_detail', pk=album.pk)
    else:
        form = AlbumForm(instance=album)

    context = {'form': form, 'title': 'Update Album', 'album': album}
    return render(request, 'musichub/album_form.html', context)


@login_required
def album_delete(request, pk):
    """Delete an album."""
    album = get_object_or_404(Album, pk=pk)

    if request.method == 'POST':
        album.delete()
        messages.success(request, 'Album deleted successfully!')
        return redirect('album_list')

    context = {'album': album}
    return render(request, 'musichub/album_confirm_delete.html', context)


# Authentication Views
def register(request):
    """User registration."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    context = {'form': form}
    return render(request, 'musichub/register.html', context)
