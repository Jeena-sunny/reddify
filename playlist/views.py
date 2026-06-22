from django.views import View
from django.shortcuts import render, redirect
from .models import Playlist
from music.models import Song


class CreatePlaylist(View):

    def get(self, request):

        playlists = Playlist.objects.filter(
            user=request.user
        )

        return render(
            request,
            'playlist.html',
            {'playlists': playlists}
        )

    def post(self, request):

        name = request.POST.get('name')

        Playlist.objects.create(
            user=request.user,
            name=name
        )

        return redirect('playlist:create')
class PlaylistList(View):

    def get(self, request):

        playlists = Playlist.objects.filter(
            user=request.user
        )

        return render(
            request,
            'list.html',
            {'playlists': playlists}
        )


class PlaylistDetail(View):

    def get(self, request, pk):

        playlist = Playlist.objects.get(
            id=pk,
            user=request.user
        )

        return render(
            request,
            'playlistdetail.html',
            {'playlist': playlist}
        )


class AddSong(View):

    def get(self, request, playlist_id, song_id):

        playlist = Playlist.objects.get(
            id=playlist_id,
            user=request.user
        )

        song = Song.objects.get(id=song_id)

        playlist.songs.add(song)

        return redirect(
            'playlist:detail',
            pk=playlist_id
        )


class RemoveSong(View):

    def get(self, request, playlist_id, song_id):

        playlist = Playlist.objects.get(
            id=playlist_id,
            user=request.user
        )

        song = Song.objects.get(id=song_id)

        playlist.songs.remove(song)

        return redirect(
            'playlist:detail',
            pk=playlist_id
        )


from django.shortcuts import redirect

class DeletePlaylist(View):

    def get(self, request, pk):

        playlist = Playlist.objects.get(
            id=pk,
            user=request.user
        )

        playlist.delete()

        return redirect(request.META.get('HTTP_REFERER', 'playlist:create'))