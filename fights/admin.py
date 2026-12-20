
from django.contrib import admin
from .models import Fighter, FightEvent, Match


@admin.register(Fighter)
class FighterAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'weight_class',
        'active',
        'user',
    )

    list_filter = ('active', 'weight_class')

    search_fields = (
        'first_name',
        'last_name',
    )

    ordering = ('last_name', 'first_name')


@admin.register(FightEvent)
class FightEventAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'date',
        'start_time',
        'location',
        'status',
    )

    list_filter = ('status', 'date')

    search_fields = (
        'name',
        'location',
    )

    ordering = ('-date',)


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = (
        'event',
        'fighter_one',
        'fighter_two',
        'result',
    )

    list_filter = ('result', 'event')

    search_fields = (
        'fighter_one__first_name',
        'fighter_one__last_name',
        'fighter_two__first_name',
        'fighter_two__last_name',
        'event__name',
    )

    # Load related records together to make the match list
    # more efficient when displaying fighter and event names.
    list_select_related = (
        'event',
        'fighter_one',
        'fighter_two',
    )
