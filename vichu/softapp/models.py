from django.db import models


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class TimetableSlot(models.Model):
    DAY_CHOICES = [
        ('Sunday', 'Sunday'),
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
    ]

    TIME_CHOICES = [
        ('8-10 AM', '8-10 AM'),
        ('10 AM-12 PM', '10 AM-12 PM'),
        ('12-1 PM', '12-1 PM (Lunch Break)'),
        ('1-3 PM', '1-3 PM'),
        ('3-5 PM', '3-5 PM'),
    ]

    day = models.CharField(max_length=10, choices=DAY_CHOICES)
    time_slot = models.CharField(max_length=15, choices=TIME_CHOICES)
    # Leave subject empty for a free slot
    subject = models.ForeignKey(
        Subject, on_delete=models.SET_NULL, null=True, blank=True
    )

    class Meta:
        unique_together = ('day', 'time_slot')

    def __str__(self):
        subject_name = self.subject.name if self.subject else 'FREE SLOT'
        return f"{self.day} | {self.time_slot} | {subject_name}"