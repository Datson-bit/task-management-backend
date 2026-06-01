from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response 
from django.contrib.auth.models import User 
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import TaskSerializer, SubTaskSerializer, StickyNoteSerializer, TagSerializer
from .models import Task, StickyNote, SubTask, Tag
from django.utils import timezone
from datetime import timedelta

@api_view(['POST'])
def register_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email')  


    if not username or not password:
        return Response({'error': 'Username and password are required'}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=400)
    
    user = User.objects.create_user(username=username, password=password, email=email)
    return Response({'message': 'User registered successfully'})


@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    if user is not None:
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access':str(refresh.access_token)
        })
    return Response({'error': 'Invalid credentials'}, status=401)

@api_view(['POST'])
def logout_user(request):  
    try:
        refresh_token = request.data.get('refresh')
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({'message': 'Logged out successfully'}, status=205)
    except Exception as e:
        return Response({'error': str(e)}, status=400)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_task(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)  # set the user here
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)



@api_view(['GET'])
@permission_classes({IsAuthenticated})
def get_tasks(request):
    tasks = Task.objects.filter(user=request.user).order_by('-due_date')
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=200)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def update_task(request, pk):
    try:
        task = Task.objects.get(id=pk, user=request.user)
    except Task.DoesNotExist:
        return Response({'error': 'Task not found'}, status=404)

    serializer = TaskSerializer(task, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_task(request, pk):
    try:
        task = Task.objects.get(id=pk, user=request.user)
    except Task.DoesNotExist:
        return Response({'error': 'Task not found'}, status=404)

    task.delete()
    return Response({'message': 'Task deleted successfully'}, status=204)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tasks_today(request):
    today = timezone.now().date()
    tasks = Task.objects.filter(user=request.user, due_date=today).order_by('-due_date')
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=200)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tasks_tomorrow(request):
    tomorrow = timezone.now().date() + timedelta(days=1)
    tasks = Task.objects.filter(user=request.user, due_date=tomorrow).order_by('-due_date')
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=200)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tasks_this_week(request):
    today = timezone.now().date()
    end_of_week = today + timedelta(days=7)
    tasks = Task.objects.filter(user=request.user, due_date__range=(today, end_of_week))
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tasks_upcoming(request):
    today = timezone.now().date()
    tasks = Task.objects.filter(user=request.user, due_date__gte=today).order_by('due_date')
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=200)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_subtask(request, pk):
    try:
        task = Task.objects.get(id=pk, user=request.user)
    except Task.DoesNotExist:
        return Response({'error': 'Task not found'}, status=404)

    serializer = SubTaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(task=task)
        return Response(serializer.data, status=201)   
    return Response(serializer.errors, status=400)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tasks_by_category(request, category):
    tasks = Task.objects.filter(user=request.user, category=category)
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=200)


# sticky note views can be added here as well
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_sticky_note(request):
    serializer = StickyNoteSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)  
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_sticky_notes(request):
    notes = StickyNote.objects.filter(user=request.user)
    serializer = StickyNoteSerializer(notes, many=True)
    return Response(serializer.data, status=200)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def update_sticky_note(request, pk):
    try:
        note = StickyNote.objects.get(id=pk, user=request.user)
    except StickyNote.DoesNotExist:
        return Response({'error': 'Sticky Note not found'}, status=404)

    serializer = StickyNoteSerializer(note, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_sticky_note(request, pk):
    try:
        note = StickyNote.objects.get(id=pk, user=request.user)
    except StickyNote.DoesNotExist:
        return Response({'error': 'Sticky Note not found'}, status=404)

    note.delete()
    return Response({'message': 'Sticky Note deleted successfully'}, status=204)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_tags(request):
    tags = Tag.objects.filter(user=request.user)
    serializer = TagSerializer(tags, many=True)
    return Response(serializer.data, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_tag(request):
    serializer = TagSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)  
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_tag(request, pk):
    try:
        tag = Tag.objects.get(id=pk, user=request.user)
    except Tag.DoesNotExist:
        return Response({'error': 'Tag not found'}, status=404)

    tag.delete()
    return Response({'message': 'Tag deleted successfully'}, status=204)

# views.py
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def tasks_by_tag(request, tag_name):
    tasks = Task.objects.filter(tags__name=tag_name)
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def search_tasks(request):
    query = request.query_params.get('q', '')
    tasks = Task.objects.filter(user=request.user, title__icontains=query)
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=200)


# In this code, we have defined the following API endpoints:
# 1. **User Registration**: `POST /auth/register/` - Registers a new user.  
# 2. **User Login**: `POST /auth/login/` - Authenticates a user and returns JWT tokens.
# 3. **Create Task**: `POST /tasks/create/` - Creates a new task for the authenticated user.