from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.views import View
from django.contrib.auth import logout,login,authenticate
from django.shortcuts import render,redirect
from django.views import View
# Create your views here.
from django.contrib import messages
from music.forms import SignUpForm, LoginForm
from music.models import Category



# Create your views here.
class Categoryview(View):
    def get(self, request):
        c=Category.objects.all()
        context={'categories':c}
        return render(request, 'Home.html',context)
class Products(View):
    def get(self, request,i):
        c = Category.objects.get(id=i)
        context = {'category.css': c}
        return render(request, 'product.html',context)

class Login(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html',context)
    def post(self,request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u = data['username']
            p = data['password']
            user = authenticate(username=u, password=p)
            if user and user.is_superuser == True:
                login(request, user)
                return redirect('music:landing')
            elif user:
                login(request, user)
                return redirect('music:landing')
            else:
                messages.error(request, 'Username or password is incorrect')
                return redirect('music:login')

class Register(View):
    def get(self, request):
        form_instance = SignUpForm()
        context = {'form': form_instance}
        return render(request, 'register.html',context)
    def post(self, request):
        form_instance = SignUpForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('music:login')
from django.views.generic import ListView
from .models import Song



from django.views.generic import ListView
from .models import Song, Artist, Category

from django.views.generic import ListView
from .models import Song, Artist, Category

class Landing(ListView):
    model = Song
    template_name = 'landing.html'
    context_object_name = 'songs'

    def get_queryset(self):
        return Song.objects.all()

    def chunk_list(self, data, size):
        return [data[i:i + size] for i in range(0, len(data), size)]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['songs_grouped'] = self.chunk_list(
            Song.objects.all(), 4
        )

        context['artists_grouped'] = self.chunk_list(
            Artist.objects.all(), 4
        )

        context['categories_grouped'] = self.chunk_list(
            Category.objects.all(), 4
        )

        return context
class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('music:login')
from music.forms import SongForm,CategoryForm,ArtistForm
class Addsong(View):
    def get(self, request):
        form_instance = SongForm()
        context = {'form': form_instance}
        return render(request, 'addsong.html',context)
    def post(self, request):
        form_instance = SongForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('music:home')




class Addartist(View):
    def get(self, request):
        form_instance = ArtistForm()
        context = {'form': form_instance}
        return render(request, 'addartist.html',context)
    def post(self, request):
        form_instance = ArtistForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('music:home')
@method_decorator(login_required,name='dispatch' )
class Addcategory(View):
    def get(self, request):
        form_instance = CategoryForm()
        context = {'form': form_instance}
        return render(request, 'addcategory.html',context)

    def post(self, request):
        form_instance = CategoryForm(request.POST, request.FILES)

        if form_instance.is_valid():
            form_instance.save()
            return redirect('music:home')

        print(form_instance.errors)
        return render(request, 'addcategory.html', {'form': form_instance})
from music.models import Song
class Detail(View):
    def get(self, request,i):

        p = Song.objects.get(id=i)
        context = {'song': p}
        return render(request, 'detail.html',context)
from django.views import View
from django.shortcuts import render
from .models import Artist, Song


class ArtistDetailView(View):
    def get(self, request, i):

        artist = Artist.objects.get(id=i)
        songs = Song.objects.filter(artist=artist)

        context = {
            'artist': artist,
            'songs': songs
        }

        return render(request, 'artist_detail.html', context)
from django.views import View
from django.shortcuts import render, get_object_or_404
from .models import Category

class CategoryDetailView(View):
    def get(self, request, i):

        category = get_object_or_404(Category, id=i)

        songs = category.songs.all()

        context = {
            'category': category,
            'songs': songs
        }
        return render(request, 'category_detail.html', context)



# delete


from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import Song

class SongDeleteView(UserPassesTestMixin, View):

    def test_func(self):
        return self.request.user.is_superuser

    def get(self, request, i):
        song = get_object_or_404(Song, id=i)
        song.delete()
        return redirect('music:landing')
from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import Category

class CategoryDeleteView(UserPassesTestMixin, View):

    def test_func(self):
        return self.request.user.is_superuser

    def get(self, request, i):
        category = get_object_or_404(Category, id=i)
        category.delete()
        return redirect('music:landing')

from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import Artist

class ArtistDeleteView(UserPassesTestMixin, View):

    def test_func(self):
        return self.request.user.is_superuser

    def get(self, request, i):
        artist = get_object_or_404(Artist, id=i)
        artist.delete()
        return redirect('music:landing')