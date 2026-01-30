from django.db import models
from django.contrib.auth.models import User
ROLE_CHOICES = [('ADMIN','Admin'),('MANAGER','Manager'),('EMPLOYEE','Employee')]
STATUS_CHOICES = [('PENDING','Pending'),('IN_PROGRESS','In Progress'),('COMPLETED','Completed')]
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    def __str__(self): return f"{self.user.username} ({self.role})"
class Project(models.Model):
    name = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self): return self.name
class Task(models.Model):
    title = models.CharField(max_length=200)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    assigned_to = models.ForeignKey(User, on_delete=models.CASCADE)
    deadline = models.DateField()
    priority = models.IntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    def __str__(self): return self.title
