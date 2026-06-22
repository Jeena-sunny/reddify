from django.urls import path
from .views import *

app_name = 'playlist'

urlpatterns = [
    path('create/', CreatePlaylist.as_view(), name='create'),
    path('list/', PlaylistList.as_view(), name='list'),
    path('detail/<int:pk>/', PlaylistDetail.as_view(), name='detail'),
    path('delete/<int:pk>/', DeletePlaylist.as_view(), name='delete'),
    path('add/<int:playlist_id>/<int:song_id>/', AddSong.as_view(), name='add_song'),
    path('remove/<int:playlist_id>/<int:song_id>/', RemoveSong.as_view(), name='remove_song'),
]