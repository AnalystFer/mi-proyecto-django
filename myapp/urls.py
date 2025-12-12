from django.urls import path 
from . import views
urlpatterns = [
    #Llamando a la vista index desde views.py
    path('', views.index, name='index'),
    #Llamando a la vista about desde views.py
    path('about/', views.about, name='about'),
    #Ejemplo de path con parametro
    path('hello/<str:username>', views.hello_world, name='hello'),
    path('projects/', views.projects, name='projects'),
    path('tasks/', views.taks, name='tasks'),
    path('create_task/', views.create_task, name='create_tasks'),
    path('create_projects/', views.create_project, name='create_projects'),
]
