"""
URL configuration for rhythmify project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin

from django.urls import path
from music import views
app_name = 'music'
urlpatterns = [
    path('admin/', admin.site.urls),
       path('', views.Categoryview.as_view(), name='home'),
    path('login', views.Login.as_view(), name='login'),
path('register', views.Register.as_view(), name='register'),
    path('landing', views.Landing.as_view(), name='landing'),
    path('logout', views.Logout.as_view(), name='logout'),
path('addsong',views.Addsong.as_view(),name='addsong'),
path('addcategory',views.Addcategory.as_view(),name='addcategory'),
    path('addartist',views.Addartist.as_view(),name='addartist'),
    path('detail/<int:i>', views.Detail.as_view(), name='detail'),
path('artist_detail/<int:i>/', views.ArtistDetailView.as_view(), name='artist_detail'),

path('category_detail/<int:i>/', views.CategoryDetailView.as_view(), name='category_detail'),

path( 'song/<int:i>/delete/',views.SongDeleteView.as_view(),name='song-delete'),
path('category/<int:i>/delete/',views.CategoryDeleteView.as_view(), name='category-delete'),
path( 'artist/<int:i>/delete/',views.ArtistDeleteView.as_view(), name='artist-delete'),

]



from django.conf.urls.static import static
from django.conf import settings

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

