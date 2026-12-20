from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import get_object_or_404, render
from django.db.models import Q
from .models import FightEvent, Fighter, Match
from .forms import FightEventForm, FighterForm, MatchForm, MatchResultForm
from django.shortcuts import redirect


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



@login_required
def fighter_list(request):
    # Only active fighters appear in the public-facing directory.
    # Inactive fighters remain in the database for historical records.
    fighters = Fighter.objects.filter(active=True).order_by(
        'last_name', 'first_name'
    )

    return render(request, 'fights/fighter_list.html', {
        'fighters': fighters,
    })

@login_required
@user_passes_test(lambda user: user.is_staff)
def fighter_create(request):
    # Only staff members can register new fighters.
    if request.method == 'POST':
        form = FighterForm(request.POST)
        if form.is_valid():
            fighter = form.save(commit=False)

            # Record the staff member who registered this fighter.
            fighter.created_by = request.user
            fighter.save()

            return redirect('fighter_detail', pk=fighter.pk)
    else:
        form = FighterForm()

    return render(request, 'fights/fighter_form.html', {
        'form': form,
    })

@login_required
def fighter_detail(request, pk):
    fighter = get_object_or_404(Fighter, pk=pk)

    # Search both fighter positions
    matches = Match.objects.filter(
        Q(fighter_one=fighter) | Q(fighter_two=fighter)
    ).select_related(
        'event', 'fighter_one', 'fighter_two'
    ).order_by('-event__date', '-event__start_time')

    # Calculate the fighter's record from match results
    record = {
        'wins': 0,
        'losses': 0,
        'draws': 0,
        'no_contests': 0,
    }

    fight_history = []

    for match in matches:
        if match.fighter_one_id == fighter.pk:
            opponent = match.fighter_two
            fighter_won = match.result == 'FIGHTER_ONE_WIN'
            fighter_lost = match.result == 'FIGHTER_TWO_WIN'
        else:
            opponent = match.fighter_one
            fighter_won = match.result == 'FIGHTER_TWO_WIN'
            fighter_lost = match.result == 'FIGHTER_ONE_WIN'

        # Pending fights are displayed but never included in the record
        if match.result == 'PENDING':
            outcome = 'Scheduled'

        elif fighter_won:
            record['wins'] += 1
            outcome = 'Win'

        elif fighter_lost:
            record['losses'] += 1
            outcome = 'Loss'

        elif match.result == 'DRAW':
            record['draws'] += 1
            outcome = 'Draw'

        elif match.result == 'NO_CONTEST':
            record['no_contests'] += 1
            outcome = 'No Contest'

        else:
            outcome = 'Unknown'

        fight_history.append({
            'match': match,
            'opponent': opponent,
            'outcome': outcome,
        })

    return render(request, 'fights/fighter_detail.html', {
        'fighter': fighter,
        'record': record,
        'fight_history': fight_history,
    })


@login_required
@user_passes_test(lambda user: user.is_staff)
def event_create(request):
    # Makes it so only staff can create events
    if request.method == 'POST':
        form = FightEventForm(request.POST)

        if form.is_valid():
            event = form.save()
            return redirect('event_detail', pk=event.pk)
    else:
        form = FightEventForm()

    return render(request, 'fights/event_form.html', {
        'form': form,
    })

@login_required
@user_passes_test(lambda user: user.is_staff)
def event_edit(request, pk):
    # Retrieve the existing event so its information can be updated.
    event = get_object_or_404(FightEvent, pk=pk)

    if request.method == 'POST':
        form = FightEventForm(request.POST, instance=event)

        if form.is_valid():
            form.save()
            return redirect('event_detail', pk=event.pk)
    else:
        # Prepopulate the form with the event's current information.
        form = FightEventForm(instance=event)

    return render(request, 'fights/event_form.html', {
        'form': form,
        'event': event,
    })

@login_required
@user_passes_test(lambda user: user.is_staff)
def matchup_create(request, pk):
    # Retrieve the event first so the new matchup is attached
    event = get_object_or_404(FightEvent, pk=pk)

    if request.method == 'POST':
        form = MatchForm(request.POST)

        if form.is_valid():
            # Save the form without committing
            match = form.save(commit=False)
            match.event = event
            match.save()

            return redirect('event_detail', pk=event.pk)
    else:
        form = MatchForm()

    return render(request, 'fights/match_form.html', {
        'form': form,
        'event': event,
    })

@login_required
@user_passes_test(lambda user: user.is_staff)
def match_result_edit(request, pk):
    # Retrieve the matchup and its associated event.
    match = get_object_or_404(
        Match.objects.select_related('event'),
        pk=pk
    )

    if request.method == 'POST':
        form = MatchResultForm(request.POST, instance=match)

        if form.is_valid():
            form.save()
            return redirect('event_detail', pk=match.event.pk)
    else:
        # Show the matchup's current result.
        form = MatchResultForm(instance=match)

    return render(request, 'fights/match_result_form.html', {
        'form': form,
        'match': match,
    })