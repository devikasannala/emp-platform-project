from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Task
import pandas as pd
@login_required
def dashboard(request):
    role = request.user.profile.role
    if role == 'ADMIN':
        tasks = Task.objects.all()
        df = pd.DataFrame(list(tasks.values()))
        summary = df.groupby('status').size().to_dict() if not df.empty else {}
        return render(request,'core/admin_dashboard.html',{'summary':summary})
    elif role == 'MANAGER':
        tasks = Task.objects.filter(project__created_by=request.user)
        return render(request,'core/manager_dashboard.html',{'tasks':tasks})
    else:
        tasks = Task.objects.filter(assigned_to=request.user)
        return render(request,'core/employee_dashboard.html',{'tasks':tasks})
@login_required
def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    if task.assigned_to == request.user:
        task.status = 'COMPLETED'
        task.save()
    return redirect('dashboard')
