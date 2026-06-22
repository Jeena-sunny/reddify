from django.views import View
from django.shortcuts import render
from django.db.models import Q
from music.models import Song

class Search(View):
    def get(self, request):
        query = request.GET.get('q', '')
        print(query)

        songs = Song.objects.filter(
            Q(title__icontains=query) |
            Q(artist__name__icontains=query) |
            Q(lyricist__icontains=query) |
            Q(music__icontains=query) |
            Q(composer__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )

        context = {
            'songs': songs,
            'query': query
        }

        return render(request, 'search.html', context)