from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Todo
from .forms import TodoForm


def todo_list(request):
    todos = Todo.objects.all()
    all_todos = Todo.objects.all()
    completed_count = all_todos.filter(completed=True).count()
    total_count = all_todos.count()
    pending_count = total_count - completed_count
    
    # Filter by status
    status_filter = request.GET.get('status', 'all')
    if status_filter == 'completed':
        todos = todos.filter(completed=True)
    elif status_filter == 'pending':
        todos = todos.filter(completed=False)
    
    # Filter by priority
    priority_filter = request.GET.get('priority', 'all')
    if priority_filter != 'all':
        todos = todos.filter(priority=priority_filter)
    
    context = {
        'todos': todos,
        'completed_count': completed_count,
        'pending_count': pending_count,
        'total_count': total_count,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
    }
    return render(request, 'todos/todo_list.html', context)


def todo_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Todo created successfully!')
            return redirect('todos:todo_list')
    else:
        form = TodoForm()
    return render(request, 'todos/todo_form.html', {'form': form, 'title': 'Create Todo'})


def todo_update(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Todo updated successfully!')
            return redirect('todos:todo_list')
    else:
        form = TodoForm(instance=todo)
    return render(request, 'todos/todo_form.html', {'form': form, 'todo': todo, 'title': 'Edit Todo'})


def todo_delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.delete()
        messages.success(request, 'Todo deleted successfully!')
        return redirect('todos:todo_list')
    return render(request, 'todos/todo_confirm_delete.html', {'todo': todo})


def todo_toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.completed = not todo.completed
    todo.save()
    messages.success(request, f'Todo marked as {"completed" if todo.completed else "pending"}!')
    return redirect('todos:todo_list')
