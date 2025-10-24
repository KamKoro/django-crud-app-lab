"""
Test cases for the music-app Django application.

This module contains comprehensive tests for models, views, forms,
and URL routing to ensure the application works correctly.
"""
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from datetime import date, time, timedelta
from .models import Artist, Album, Song
from .forms import ArtistForm, AlbumForm, SongForm


class ModelTests(TestCase):
    """Test cases for the music app models."""

    def setUp(self):
        """Set up test data."""
        self.artist = Artist.objects.create(
            name="Test Artist",
            bio="A test artist for testing purposes",
            country="USA",
            birth_date=date(1990, 1, 1)
        )
        
        self.album = Album.objects.create(
            title="Test Album",
            artist=self.artist,
            release_date=date(2020, 1, 1),
            genre="Rock",
            cover_image="https://example.com/cover.jpg"
        )
        
        self.song = Song.objects.create(
            title="Test Song",
            artist=self.artist,
            album=self.album,
            duration=timedelta(minutes=3, seconds=30),
            track_number=1,
            genre="Rock",
            lyrics="Test lyrics for the song",
            audio_file="https://example.com/song.mp3"
        )

    def test_artist_creation(self):
        """Test Artist model creation and string representation."""
        self.assertEqual(str(self.artist), "Test Artist")
        self.assertEqual(self.artist.name, "Test Artist")
        self.assertEqual(self.artist.country, "USA")
        self.assertTrue(self.artist.created_at)
        self.assertTrue(self.artist.updated_at)

    def test_album_creation(self):
        """Test Album model creation and string representation."""
        self.assertEqual(str(self.album), "Test Album by Test Artist")
        self.assertEqual(self.album.title, "Test Album")
        self.assertEqual(self.album.artist, self.artist)
        self.assertEqual(self.album.genre, "Rock")

    def test_song_creation(self):
        """Test Song model creation and string representation."""
        self.assertEqual(str(self.song), "Test Song by Test Artist")
        self.assertEqual(self.song.title, "Test Song")
        self.assertEqual(self.song.artist, self.artist)
        self.assertEqual(self.song.album, self.album)
        self.assertEqual(self.song.track_number, 1)

    def test_artist_album_relationship(self):
        """Test the relationship between Artist and Album."""
        albums = self.artist.albums.all()
        self.assertEqual(albums.count(), 1)
        self.assertEqual(albums.first(), self.album)

    def test_artist_song_relationship(self):
        """Test the relationship between Artist and Song."""
        songs = self.artist.songs.all()
        self.assertEqual(songs.count(), 1)
        self.assertEqual(songs.first(), self.song)

    def test_album_song_relationship(self):
        """Test the relationship between Album and Song."""
        songs = self.album.songs.all()
        self.assertEqual(songs.count(), 1)
        self.assertEqual(songs.first(), self.song)

    def test_artist_unique_constraint(self):
        """Test that artist names must be unique."""
        with self.assertRaises(Exception):
            Artist.objects.create(name="Test Artist")

    def test_album_unique_together_constraint(self):
        """Test that album title and artist combination must be unique."""
        with self.assertRaises(Exception):
            Album.objects.create(
                title="Test Album",
                artist=self.artist,
                release_date=date(2021, 1, 1)
            )

    def test_song_unique_together_constraint(self):
        """Test that song title and artist combination must be unique."""
        with self.assertRaises(Exception):
            Song.objects.create(
                title="Test Song",
                artist=self.artist,
                duration=timedelta(minutes=4)
            )


class ViewTests(TestCase):
    """Test cases for the music app views."""

    def setUp(self):
        """Set up test data and client."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        self.artist = Artist.objects.create(
            name="Test Artist",
            bio="A test artist",
            country="USA"
        )
        
        self.album = Album.objects.create(
            title="Test Album",
            artist=self.artist,
            release_date=date(2020, 1, 1)
        )
        
        self.song = Song.objects.create(
            title="Test Song",
            artist=self.artist,
            album=self.album,
            duration=timedelta(minutes=3, seconds=30)
        )

    def test_home_view(self):
        """Test the home page view."""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Artists')
        self.assertContains(response, 'Albums')
        self.assertContains(response, 'Songs')

    def test_artist_list_view(self):
        """Test the artist list view."""
        response = self.client.get(reverse('artist_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Artist')

    def test_artist_detail_view(self):
        """Test the artist detail view."""
        response = self.client.get(reverse('artist_detail', args=[self.artist.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Artist')

    def test_artist_create_view_requires_login(self):
        """Test that artist create view requires login."""
        response = self.client.get(reverse('artist_create'))
        self.assertRedirects(response, f'/login/?next={reverse("artist_create")}')

    def test_artist_create_view_with_login(self):
        """Test artist create view with authenticated user."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('artist_create'))
        self.assertEqual(response.status_code, 200)

    def test_artist_create_post(self):
        """Test creating an artist via POST request."""
        self.client.login(username='testuser', password='testpass123')
        data = {
            'name': 'New Artist',
            'bio': 'A new test artist',
            'country': 'Canada',
            'birth_date': '1985-05-15'
        }
        response = self.client.post(reverse('artist_create'), data)
        self.assertRedirects(response, reverse('artist_list'))
        self.assertTrue(Artist.objects.filter(name='New Artist').exists())

    def test_song_list_view(self):
        """Test the song list view."""
        response = self.client.get(reverse('song_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Song')

    def test_song_detail_view(self):
        """Test the song detail view."""
        response = self.client.get(reverse('song_detail', args=[self.song.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Song')

    def test_album_list_view(self):
        """Test the album list view."""
        response = self.client.get(reverse('album_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Album')

    def test_album_detail_view(self):
        """Test the album detail view."""
        response = self.client.get(reverse('album_detail', args=[self.album.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Album')

    def test_search_functionality(self):
        """Test search functionality in list views."""
        # Test artist search
        response = self.client.get(reverse('artist_list'), {'search': 'Test'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Artist')
        
        # Test song search
        response = self.client.get(reverse('song_list'), {'search': 'Test'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Song')
        
        # Test album search
        response = self.client.get(reverse('album_list'), {'search': 'Test'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Album')

    def test_register_view(self):
        """Test user registration view."""
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

    def test_register_post(self):
        """Test user registration via POST request."""
        data = {
            'username': 'newuser',
            'password1': 'complexpassword123',
            'password2': 'complexpassword123'
        }
        response = self.client.post(reverse('register'), data)
        self.assertRedirects(response, reverse('home'))
        self.assertTrue(User.objects.filter(username='newuser').exists())


class FormTests(TestCase):
    """Test cases for the music app forms."""

    def setUp(self):
        """Set up test data."""
        self.artist = Artist.objects.create(
            name="Test Artist",
            bio="A test artist",
            country="USA"
        )
        
        self.album = Album.objects.create(
            title="Test Album",
            artist=self.artist,
            release_date=date(2020, 1, 1)
        )

    def test_artist_form_valid(self):
        """Test ArtistForm with valid data."""
        data = {
            'name': 'New Artist',
            'bio': 'A new artist bio',
            'country': 'Canada',
            'birth_date': '1985-05-15'
        }
        form = ArtistForm(data=data)
        self.assertTrue(form.is_valid())

    def test_artist_form_invalid(self):
        """Test ArtistForm with invalid data."""
        data = {
            'name': '',  # Required field missing
            'bio': 'A bio',
            'country': 'USA'
        }
        form = ArtistForm(data=data)
        self.assertFalse(form.is_valid())

    def test_song_form_valid(self):
        """Test SongForm with valid data."""
        data = {
            'title': 'New Song',
            'artist': self.artist.pk,
            'album': self.album.pk,
            'duration': '03:30',
            'track_number': 1,
            'genre': 'Rock'
        }
        form = SongForm(data=data)
        self.assertTrue(form.is_valid())

    def test_album_form_valid(self):
        """Test AlbumForm with valid data."""
        data = {
            'title': 'New Album',
            'artist': self.artist.pk,
            'release_date': '2021-01-01',
            'genre': 'Pop'
        }
        form = AlbumForm(data=data)
        self.assertTrue(form.is_valid())

    def test_album_form_invalid(self):
        """Test AlbumForm with invalid data."""
        data = {
            'title': '',  # Required field missing
            'artist': self.artist.pk,
            'release_date': '2021-01-01'
        }
        form = AlbumForm(data=data)
        self.assertFalse(form.is_valid())


class URLTests(TestCase):
    """Test cases for URL routing."""

    def test_home_url(self):
        """Test home URL."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_artist_urls(self):
        """Test artist-related URLs."""
        artist = Artist.objects.create(name="Test Artist")
        
        # Test artist list
        response = self.client.get('/artists/')
        self.assertEqual(response.status_code, 200)
        
        # Test artist detail
        response = self.client.get(f'/artists/{artist.pk}/')
        self.assertEqual(response.status_code, 200)
        
        # Test artist create (should redirect to login)
        response = self.client.get('/artists/create/')
        self.assertEqual(response.status_code, 302)

    def test_song_urls(self):
        """Test song-related URLs."""
        artist = Artist.objects.create(name="Test Artist")
        album = Album.objects.create(title="Test Album", artist=artist, release_date=date(2020, 1, 1))
        song = Song.objects.create(title="Test Song", artist=artist, album=album, duration=timedelta(minutes=3))
        
        # Test song list
        response = self.client.get('/songs/')
        self.assertEqual(response.status_code, 200)
        
        # Test song detail
        response = self.client.get(f'/songs/{song.pk}/')
        self.assertEqual(response.status_code, 200)

    def test_album_urls(self):
        """Test album-related URLs."""
        artist = Artist.objects.create(name="Test Artist")
        album = Album.objects.create(title="Test Album", artist=artist, release_date=date(2020, 1, 1))
        
        # Test album list
        response = self.client.get('/albums/')
        self.assertEqual(response.status_code, 200)
        
        # Test album detail
        response = self.client.get(f'/albums/{album.pk}/')
        self.assertEqual(response.status_code, 200)

    def test_authentication_urls(self):
        """Test authentication-related URLs."""
        # Test register
        response = self.client.get('/register/')
        self.assertEqual(response.status_code, 200)
        
        # Test login
        response = self.client.get('/login/')
        self.assertEqual(response.status_code, 200)
        
        # Test logout
        response = self.client.get('/logout/')
        self.assertEqual(response.status_code, 302)  # Redirects to home
