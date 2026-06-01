from django.db import models
from django.contrib.auth.models import User



class Tag(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.name
    
    class Meta:
        unique_together = ['user', 'name']

class Task(models.Model):
    CATEGORY_CHOICES =[
        ('personal', 'Personal'),
        ('work', 'Work'),
        ('others', 'Others')
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES,default='personal')
    tags = models.ManyToManyField(Tag, blank=True)


    def __str__(self):
        return self.title


class SubTask(models.Model):
    task = models.ForeignKey(Task, related_name='subtasks', on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title
    

class StickyNote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    title = models.CharField(max_length=255, blank=True)
    color = models.CharField(max_length=20, default='yellow')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Sticky Note by {self.user.username}"
