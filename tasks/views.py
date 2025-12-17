from django.shortcuts import render
from .models import Task

def task_list(request):
    # This pulls all your tasks from the database
    tasks = Task.objects.all()
    
    # This 'renders' the HTML template and passes the data to it
    return render(request, 'tasks/task_list.html', {'tasks': tasks})
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def complete_task(request, task_id): # task_id must be a parameter here
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('task_list') # Redirect back to the list

def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete() # This removes it from the database forever
    return redirect('task_list')

def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title') # Get the text from the input box
        if title:
            Task.objects.create(title=title) # Create the task in the database
    return redirect('task_list')
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title') # Grab what the user typed
        if title:
            Task.objects.create(title=title) # Create it in the DB
    return redirect('task_list') # Refresh the page to show the new task