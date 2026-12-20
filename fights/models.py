
from django.conf import settings
from django.db import models


class Fighter(models.Model):
    # Fighters are able to opitionally have an account login
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='fighter_profile'
    )

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    weight_class = models.CharField(max_length=50, blank=True)

    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class FightEvent(models.Model):
    class EventStatus(models.TextChoices):
        PLANNED = 'PLANNED', 'Planned'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    name = models.CharField(max_length=100)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    location = models.CharField(max_length=150)

    status = models.CharField(
        max_length=10,
        choices=EventStatus.choices,
        default=EventStatus.PLANNED
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.date}"

    def clean(self):
        # Makes it so events end date can't be before start date
        from django.core.exceptions import ValidationError

        if self.start_time and self.end_time:
            if self.end_time <= self.start_time:
                raise ValidationError({
                    'end_time': 'The end time must be later than the start time.'
                })


class Match(models.Model):
    class Result(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        FIGHTER_ONE_WIN = 'FIGHTER_ONE_WIN', 'Fighter 1 Wins'
        FIGHTER_TWO_WIN = 'FIGHTER_TWO_WIN', 'Fighter 2 Wins'
        DRAW = 'DRAW', 'Draw'
        NO_CONTEST = 'NO_CONTEST', 'No Contest'

    # Each match belongs to one event. An event is able to have multiple matches
    event = models.ForeignKey(
        FightEvent,
        on_delete=models.CASCADE,
        related_name='matches'
    )

    # Separate relationships let us identify each fighter's postion and record the correct results
    
    fighter_one = models.ForeignKey(
        Fighter,
        on_delete=models.PROTECT,
        related_name='matches_as_fighter_one'
    )

    fighter_two = models.ForeignKey(
        Fighter,
        on_delete=models.PROTECT,
        related_name='matches_as_fighter_two'
    )

    result = models.CharField(
        max_length=20,
        choices=Result.choices,
        default=Result.PENDING
    )

    def clean(self):
        super().clean()

        # A fighter cannot be matched against themselves.
        if (
            self.fighter_one_id is not None
            and self.fighter_one_id == self.fighter_two_id
        ):
            from django.core.exceptions import ValidationError
            raise ValidationError(
                "A fighter cannot compete against themselves."
            )

    def __str__(self):
        return (
            f"{self.fighter_one} vs {self.fighter_two} "
            f"({self.event})"
        )
