from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import FightEvent


@login_required
def event_list(request):
    # Show the newest events first
    events = FightEvent.objects.all().order_by('-date', '-start_time')

    return render(
        request,
        'fights/event_list.html',
        {'events': events}
    )


@login_required
def event_detail(request, pk):
    # Retrieve the selected event or return a 404 page
    event = get_object_or_404(FightEvent, pk=pk)

    # Load the related fighter and event records efficiently displaying event's matchups
    matches = event.matches.select_related(
        'fighter_one',
        'fighter_two'
    ).all()

    return render(
        request,
        'fights/event_detail.html',
        {
            'event': event,
            'matches': matches,
        }
    )
