from django.contrib import admin
from .models import Task, SubTask, StickyNote, Tag

admin.site.register([  Task, SubTask, StickyNote, Tag]) 