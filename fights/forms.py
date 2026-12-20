
"""
Defines the forms staff use to create fight events and schedule matchups.
ModelForm handles field generation, input validation, the saving of records to the database
"""

from django import forms
from .models import FightEvent, Fighter, Match


class FightEventForm(forms.ModelForm):
    class Meta:
        model = FightEvent
        fields = ['name', 'date', 'start_time', 'end_time', 'location', 'status']

        # Use browser-native date and time controls for easier scheduling
        widgets = {
        'date': forms.DateInput(attrs={'type': 'date'}),
        'start_time': forms.TimeInput(attrs={'type': 'time'}),
        'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }

class FighterForm(forms.ModelForm):
    class Meta:
        model = Fighter
        fields = ['first_name', 'last_name', 'weight_class', 'active']


class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['fighter_one', 'fighter_two', 'result']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Allows only active fighters to be matched
        self.fields['fighter_one'].queryset = Fighter.objects.filter(
            active=True
        ).order_by('last_name', 'first_name')

        self.fields['fighter_two'].queryset = Fighter.objects.filter(
            active=True
        ).order_by('last_name', 'first_name')

class MatchResultForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['result']