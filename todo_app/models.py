tags as a comma‑separated list.  You can extend this model or normalise
tags into a separate table if needed.
"""
Database models for the todo_app.

INSTRUCTIONS FOR THIS FILE:
------------------------------------------------------------
* This file defines the Django models for the todo_app project.
* To make changes to the data structure (fields, types, etc.), edit the model classes here.
* After modifying models, run 'python manage.py makemigrations' and 'python manage.py migrate' to apply changes to the database.
* Each model class should inherit from django.db.models.Model.
* Add new fields as class attributes using Django field types (e.g., CharField, DateTimeField).
* Use 'choices' for fields with limited options (see PRIORITY_CHOICES example).
* Use 'auto_now_add=True' for fields that should be set automatically on creation (e.g., created_at).
* For optional fields, set 'blank=True' (and 'null=True' for non-string fields).
* To represent relationships (e.g., user ownership), use ForeignKey, ManyToManyField, or OneToOneField as needed.
* To add custom methods for model logic, define them as class methods (see tag_list example).
* Always provide a __str__ method for readable model representation.
* For tag functionality, tags are stored as a comma-separated string; use tag_list() to get them as a list.
* If you want to normalize tags, create a separate Tag model and use ManyToManyField.
* For more info, see Django docs: https://docs.djangoproject.com/en/stable/topics/db/models/
------------------------------------------------------------
"""
from django.db import models



class Task(models.Model):
    """
    Represents a to‑do item with optional metadata and a lock flag.

    Fields:
        - title: The name of the task (required, max 255 chars).
        - description: Optional detailed text about the task.
        - completed: Boolean, True if the task is done.
        - priority: String, must be one of 'low', 'medium', or 'high'.
        - created_at: Date/time when the task was created (auto-set).
        - due_date: The deadline for the task (required).
        - tags: Optional, comma-separated list of tags as a string.
        - locked: Boolean, True if the task is locked (cannot be edited).

    Methods:
        - __str__: Returns a readable string with the task’s title and ID.
        - tag_list: Returns the tags as a list of strings, splitting the tags field by commas and trimming whitespace.
    """

    # Choices for the priority field. Only these values are allowed.
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    title = models.CharField(max_length=255)  # Task name (required)
    description = models.TextField(blank=True)  # Optional description
    completed = models.BooleanField(default=False)  # True if task is done
    priority = models.CharField(max_length=6, choices=PRIORITY_CHOICES)  # Priority level
    created_at = models.DateTimeField(auto_now_add=True)  # Set on creation
    due_date = models.DateTimeField()  # Deadline for the task
    tags = models.CharField(max_length=255, blank=True)  # Comma-separated tags
    locked = models.BooleanField(default=False)  # True if task is locked


    def __str__(self) -> str:
        """
        String representation for the admin and shell.
        Returns the title and the task's ID.
        """
        return f"{self.title} (id={self.id})"

    def tag_list(self) -> list[str]:
        """
        Return the list of tags as a list of strings.
        Splits the tags field by commas, trims whitespace, and removes empty tags.
        """
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(',') if t.strip()]
