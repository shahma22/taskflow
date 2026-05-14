from django.shortcuts import render, redirect
from .models import Task

def index(request):
    tasks = Task.objects.all().order_by('-created')
    pending_count = Task.objects.filter(done=False).count()
    done_count = Task.objects.filter(done=True).count()
    total = tasks.count()
    progress = int((done_count / total) * 100) if total > 0 else 0
    return render(request, 'tasks/index.html', {
        'tasks': tasks,
        'pending_count': pending_count,
        'done_count': done_count,
        'progress': progress,
    })

def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        priority = request.POST.get('priority')
        due_date = request.POST.get('due_date') or None
        Task.objects.create(title=title, priority=priority, due_date=due_date)
    return redirect('index')

def complete_task(request, pk):
    task = Task.objects.get(id=pk)
    task.done = True
    task.save()
    return redirect('index')

def delete_task(request, pk):
    task = Task.objects.get(id=pk)
    task.delete()
    return redirect('index')
