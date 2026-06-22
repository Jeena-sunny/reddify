from music.models import CustomUser
from django.contrib.auth.forms import UserCreationForm
from django import forms



class SignUpForm(UserCreationForm):
    gender_choices = (('male','male'),('female','female'))
    role_choices = (('admin','admin'),('user','user'))

    gender = forms.ChoiceField(choices=gender_choices, widget=forms.RadioSelect)
    role = forms.ChoiceField(choices=role_choices)

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password1', 'password2', 'phone', 'gender', 'role')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.help_text = None
class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
from music.models import Song,Category
from django import forms
from .models import Song, Artist


class SongForm(forms.ModelForm):
    class Meta:
        model = Song
        fields = '__all__'
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
class ArtistForm(forms.ModelForm):
    class Meta:
        model = Artist
        fields = '__all__'