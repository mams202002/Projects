from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):

    height = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Height (in cm or inches)",
        help_text="Enter your height."
    )
    date_of_birth = models.DateField(
        null=True,
        blank=True,
        verbose_name="Date of Birth",
        help_text="Format: YYYY-MM-DD"
    )
    current_city = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Current City"
    )
    nba_team = models.CharField(max_length=100, null=True, blank=True)
    soccer_team = models.CharField(max_length=100, null=True, blank=True)
    current_basketball_team = models.CharField(max_length=100, null=True, blank=True)







    def __str__(self):
        return self.username


class WeightEntry(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    date = models.DateField()
    weight = models.DecimalField(max_digits=5, decimal_places=2) # e.g., 85.50

    class Meta:
        ordering = ['-date']
        unique_together = ('user', 'date') 

    def __str__(self):
        return f"{self.user.username}'s weight on {self.date}: {self.weight}"


