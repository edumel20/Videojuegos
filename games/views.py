from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.utils.text import slugify

from .models import Game
from .forms import AddGameForm, EditGameForm

def game_list(request):
    games = Game.objects.all()
    return render(
        request,
        'games/game/list.html',
        {'games': games, 'subtitle': 'Todos los videojuegos'}
    )

def game_detail(request, game_slug: str):
    try:
        game = Game.objects.get(slug=game_slug)
    except Game.DoesNotExist:
        return HttpResponse(f'Videogame with slug {game_slug} does not exist!!!')
    return render (
        request,
        'games/game/detail.html',
        {'game': game}
    )

def game_list_completed(request):
    games = Game.objects.filter(completed=True)
    return render (
        request, 'games/game/list.html', {'games': games, 'subtitle': 'Juegos Completados'}
    )



def game_list_pending(request):
    games = Game.objects.filter(completed=False)
    return render (
        request, 'games/game/list.html', {'games': games, 'subtitle': 'Juegos Pendientes'}
    )



def delete_game(request, game_slug: str):
    game = Game.objects.get(slug=game_slug)
    game.delete()
    return redirect('games:game-list')


def toggle_game(request, game_slug: str):
    game = Game.objects.get(slug=game_slug)
    game.completed = not game.completed
    game.save()
    return redirect('games:game-list')



def add_game(request):
    if request.method == 'POST':
        if (form := AddGameForm(request.POST)).is_valid():
            game = form.save(commit=False)
            game.slug = slugify(game.title)
            game.save()
            return redirect('games:game-list')
    else:
        form = AddGameForm()
    return render(request, 'games/game/add.html', {'form': form, 'subtitle': 'Añadir videojuego'})



def edit_game(request, game_slug: str):
    game = Game.objects.get(slug=game_slug)
    if request.method == 'POST':
        if (form := EditGameForm(request.POST, instance=game)).is_valid():
            game = form.save(commit=False)
            game.slug = slugify(game.title)
            game.save()
            return redirect('games:game-list')
    else:
        form = EditGameForm(instance=game)
    return render (
        request,
        'games/game/edit.html',
        {'game': game, 'form': form, 'subtitle': 'Editar videojuego'}
    )