from django import forms

from .models import Game


class AddGameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = ('title', 'description')

class EditGameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = ('title', 'description')