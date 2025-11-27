"""
URLs pour l'application de gestion des tâches.
"""
from django.urls import path
from . import views

urlpatterns = [
    # Liste des tâches (page principale)
    path('', views.task_list, name='task_list'),
    
    # Ajouter une tâche
    path('add/', views.task_add, name='task_add'),
    
    # Ajout rapide (AJAX)
    path('quick-add/', views.task_quick_add, name='task_quick_add'),
    
    # Modifier une tâche
    path('<int:pk>/edit/', views.task_edit, name='task_edit'),
    
    # Basculer l'état d'une tâche
    path('<int:pk>/toggle/', views.task_toggle, name='task_toggle'),
    
    # Supprimer une tâche
    path('<int:pk>/delete/', views.task_delete, name='task_delete'),
    
    # Catégories
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_add, name='category_add'),
    path('categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
]
