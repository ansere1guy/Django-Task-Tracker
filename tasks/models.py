from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200) # The name of the task
    description = models.TextField(blank=True) # Details about the task
    completed = models.BooleanField(default=False) # Is it done?
    created_at = models.DateTimeField(auto_now_add=True) # Timestamp

    def __str__(self):
        return self.title
