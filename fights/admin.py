
from django.contrib import admin
from .models import Fighter, FightEvent, Match


@admin.register(Fighter)
class FighterAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'weight_class',
        'active',
        'created_by',
    )

    list_filter = ('active', 'weight_class')

    search_fields = (
        'first_name',
        'last_name',
    )

    ordering = ('last_name', 'first_name')

    # Automatically records the staff member who creates a fighter.
    # Editing an existing fighter does not change the original creator.
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user

        super().save_model(request, obj, form, change)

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
