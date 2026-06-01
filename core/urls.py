
from .views import register_user, login_user, create_task, get_tasks, update_task, delete_task, tasks_this_week, tasks_today, tasks_upcoming, create_subtask, tasks_by_category, create_sticky_note, update_sticky_note, delete_sticky_note, get_sticky_notes, list_tags, create_tag , logout_user, tasks_tomorrow, tasks_by_tag,delete_tag, search_tasks
from rest_framework_simplejwt.views import TokenRefreshView, TokenObtainPairView
from django.urls import path 


urlpatterns = [
    path('auth/register/', register_user),
    path('auth/login/', login_user),
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/logout/', logout_user),
    path('tasks/', get_tasks),
    path('tasks/create/', create_task),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name="token_refresh"),
    path('tasks/<int:pk>/update/', update_task),
    path('tasks/<int:pk>/delete/', delete_task),
    path('tasks/tomorrow/', tasks_tomorrow),
    path('tasks/this-week/', tasks_this_week),
    path('tasks/today/', tasks_today),
    path('tasks/upcoming/', tasks_upcoming),
    path('tasks/<int:pk>/subtasks/create/', create_subtask),
    path('tasks/category/<str:category>/', tasks_by_category),
    path('sticky-notes/create/', create_sticky_note),
    path('sticky-notes/<int:pk>/update/', update_sticky_note),
    path('sticky-notes/<int:pk>/delete/', delete_sticky_note),
    path('sticky-notes/', get_sticky_notes),
    path('tags/', list_tags),
    path('tags/create/', create_tag),
    path('tasks/tag/<str:tag_name>/', tasks_by_tag),
    path('tags/<int:pk>/delete/', delete_tag),
    path('tasks/search/', search_tasks),
]
