from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from .models import Project, Task
from .forms import CreateNewTask, CreateNewProject
# Create your views here.
def index(request):
    title = 'Welcome to Django!!!'
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def hello_world(request, username):
    print("Username recibido:", username)
    return HttpResponse("<h1>Hello %s </h1>" % username)

def projects(request):
    #projects = list(Project.objects.values())
    projecs = Project.objects.all()
    return render(request, 'projects/projects.html', 
                  {'projects':projecs})

def taks(request):
    #task = Task.objects.get(title=title)  
    taks = Task.objects.all()
    return render(request, 'tasks/taks.html', 
                  {'taks':taks}) 

def create_task(request):
    if request.method == 'GET':
        #Simplemente renderizamos el formulario
        return render(request, 'tasks/create_task.html',{'form': CreateNewTask()})
    else: 
        #Estos son los campos del modelo que vienen en el formulario
        Task.objects.create(title = request.POST['title'], 
                            description = request.POST['description'],
                            project_id= 1)
        #Redireccionamos a la vista de tareas
        return redirect('tasks')
        
def create_project(request):
    if request.method == 'GET':
        return render(request, 'projects/create_projects.html',{'form': CreateNewProject()})
    else:
        Project.objects.create(name = request.POST['name'])
        return redirect('projects')
