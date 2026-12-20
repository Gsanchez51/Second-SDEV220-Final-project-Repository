
from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),

    # Staff event management.
    path('events/new/', views.event_create, name='event_create'),

    # Individual event details.
    path('events/<int:pk>/', views.event_detail, name='event_detail'),

    path(
        'events/<int:pk>/edit/',
        views.event_edit,
        name='event_edit'
    ),

    # Add matchups to an existing event.
    path(
        'events/<int:pk>/matches/new/',
        views.matchup_create,
        name='matchup_create'
    ),

    path(
        'matches/<int:pk>/result/edit/',
        views.match_result_edit,
        name='match_result_edit'
    ),

    # Fighter directory and individual profiles.
    path('fighters/', views.fighter_list, name='fighter_list'),
    path('fighters/new/', views.fighter_create, name='fighter_create'),
    path('fighters/<int:pk>/', views.fighter_detail, name='fighter_detail'),
]
