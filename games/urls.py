from django.urls import path

from . import views


app_name = 'games'

urlpatterns = [
    path('', views.game_list, name='game-list'),
    path('games/add', views.add_game, name='add-game'),
    path('completed/', views.game_list_completed, name='completed-games'),
    path('pending', views.game_list_pending, name='pending-games'),
    path('<slug:game_slug>/', views.game_detail, name='game-detail'),
    path('<slug:game_slug>/edit', views.edit_game, name='game-edit'),
    path('<slug:game_slug>/delete', views.delete_game, name='game-delete'),
    path('<slug:game_slug>/toggle', views.toggle_game, name='game-toggle')
]