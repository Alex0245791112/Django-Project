from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Album, Review
from django.contrib.auth.decorators import user_passes_test
from .models import Album
from .forms import AlbumForm


def home(request):
    albums = Album.objects.all()
    return render(request, 'reviews/home.html', {'albums': albums})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'reviews/register.html', {'form': form})


def album_detail(request, album_id):
    album = get_object_or_404(Album, id=album_id)
    return render(request, 'reviews/album_detail.html', {'album': album})


@login_required
def add_review(request, album_id):
    if request.method == 'POST':
        Review.objects.create(
            album_id=album_id,
            user=request.user,
            rating=request.POST['rating'],
            text=request.POST['comment']  # match your Review model
        )
    return redirect('album_detail', album_id=album_id)

def profile(request):
    return render(request, 'registration/profile.html')

@user_passes_test(lambda u: u.is_superuser)
def add_album(request):
    if request.method == 'POST':
        title = request.POST['title']
        artist = request.POST['artist']
        genre = request.POST['genre']
        release_year = request.POST['release_year']
        Album.objects.create(
            title=title,
            artist=artist,
            genre=genre,
            release_year=release_year
        )
        return redirect('home')
    return render(request, 'reviews/add_album.html')

def add_album(request):
    if request.method == 'POST':
        form = AlbumForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AlbumForm()
    return render(request, 'reviews/add_album.html', {'form': form})

def album_list(request):
    albums = Album.objects.prefetch_related('reviews').all()
    return render(request, 'albums.html', {'albums': albums})
