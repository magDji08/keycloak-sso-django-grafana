"""
Vues pour l'application de gestion des tâches.
Toutes les vues sont protégées par @login_required.
L'authentification passe par Keycloak (OIDC).
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.utils import timezone
from .models import Task, Category
from .forms import TaskForm, CategoryForm, QuickTaskForm


def home_view(request):
    """
    Page d'accueil avec statistiques si connecté.
    """
    context = {}
    if request.user.is_authenticated:
        tasks = Task.objects.filter(user=request.user)
        context['total_tasks'] = tasks.count()
        context['completed_tasks'] = tasks.filter(done=True).count()
        context['pending_tasks'] = tasks.filter(done=False).count()
        context['categories_count'] = Category.objects.filter(user=request.user).count()
    return render(request, 'home.html', context)


@login_required
def task_list(request):
    """
    Affiche la liste des tâches de l'utilisateur connecté avec filtres.
    """
    tasks = Task.objects.filter(user=request.user)
    categories = Category.objects.filter(user=request.user)
    
    # Récupérer les paramètres de filtre
    current_status = request.GET.get('status', '')
    current_category = request.GET.get('category', '')
    current_priority = request.GET.get('priority', '')
    current_search = request.GET.get('search', '')
    
    # Statistiques (avant filtres)
    all_tasks = Task.objects.filter(user=request.user)
    total_tasks = all_tasks.count()
    completed_tasks = all_tasks.filter(done=True).count()
    pending_tasks = all_tasks.filter(done=False).count()
    
    # Calculer les tâches en retard
    today = timezone.now().date()
    overdue_tasks = all_tasks.filter(done=False, due_date__lt=today).count()
    
    # Appliquer les filtres
    if current_status == 'pending':
        tasks = tasks.filter(done=False)
    elif current_status == 'done':
        tasks = tasks.filter(done=True)
    elif current_status == 'overdue':
        tasks = tasks.filter(done=False, due_date__lt=today)
    
    if current_category:
        try:
            tasks = tasks.filter(category_id=int(current_category))
        except ValueError:
            pass
    
    if current_priority:
        tasks = tasks.filter(priority=current_priority)
    
    if current_search:
        tasks = tasks.filter(
            Q(title__icontains=current_search) | 
            Q(description__icontains=current_search)
        )
    
    # Tri : tâches non terminées d'abord, puis par priorité et date
    priority_order = {'high': 0, 'medium': 1, 'low': 2}
    tasks = sorted(tasks, key=lambda x: (x.done, priority_order.get(x.priority, 1), -x.created_at.timestamp()))
    
    # Nom de la catégorie courante
    current_category_name = None
    if current_category:
        try:
            cat = Category.objects.get(pk=int(current_category), user=request.user)
            current_category_name = cat.name
        except (Category.DoesNotExist, ValueError):
            pass
    
    context = {
        'tasks': tasks,
        'categories': categories,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'overdue_tasks': overdue_tasks,
        'current_status': current_status,
        'current_category': current_category,
        'current_category_name': current_category_name,
        'current_priority': current_priority,
        'current_search': current_search,
    }
    return render(request, 'tasks/task_list.html', context)


@login_required
def task_add(request):
    """
    Ajoute une nouvelle tâche pour l'utilisateur connecté.
    """
    if request.method == 'POST':
        form = TaskForm(request.POST, user=request.user)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, f'Tâche "{task.title}" ajoutée avec succès!')
            return redirect('task_list')
    else:
        form = TaskForm(user=request.user)
    
    return render(request, 'tasks/task_form.html', {
        'form': form, 
        'action': 'Ajouter',
        'categories': Category.objects.filter(user=request.user)
    })


@login_required
@require_POST
def task_quick_add(request):
    """
    Ajout rapide d'une tâche via AJAX.
    """
    title = request.POST.get('title', '').strip()
    if title:
        task = Task.objects.create(
            title=title,
            user=request.user
        )
        return JsonResponse({
            'success': True,
            'task': {
                'id': task.id,
                'title': task.title,
                'done': task.done,
                'priority': task.priority,
            }
        })
    return JsonResponse({'success': False, 'error': 'Titre requis'})


@login_required
def task_edit(request, pk):
    """
    Modifie une tâche existante.
    """
    task = get_object_or_404(Task, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, f'Tâche "{task.title}" modifiée!')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task, user=request.user)
    
    return render(request, 'tasks/task_form.html', {
        'form': form,
        'action': 'Modifier',
        'task': task,
        'categories': Category.objects.filter(user=request.user)
    })


@login_required
def task_toggle(request, pk):
    """
    Bascule l'état d'une tâche (fait/non fait).
    """
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.done = not task.done
    task.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'done': task.done,
            'message': f'Tâche {"terminée" if task.done else "réactivée"}!'
        })
    
    status = "terminée" if task.done else "en cours"
    messages.info(request, f'Tâche "{task.title}" marquée comme {status}.')
    return redirect('task_list')


@login_required
def task_delete(request, pk):
    """
    Supprime une tâche.
    """
    task = get_object_or_404(Task, pk=pk, user=request.user)
    title = task.title
    task.delete()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'message': f'Tâche "{title}" supprimée!'})
    
    messages.warning(request, f'Tâche "{title}" supprimée.')
    return redirect('task_list')


# ============== Catégories ==============

@login_required
def category_list(request):
    """
    Liste des catégories de l'utilisateur avec comptage des tâches.
    """
    categories = Category.objects.filter(user=request.user)
    
    # Enrichir chaque catégorie avec les compteurs de tâches
    categories_with_stats = []
    for cat in categories:
        cat_tasks = Task.objects.filter(user=request.user, category=cat)
        cat.task_count = cat_tasks.count()
        cat.done_count = cat_tasks.filter(done=True).count()
        cat.pending_count = cat_tasks.filter(done=False).count()
        # Calcul du pourcentage de progression
        cat.progress = int((cat.done_count / cat.task_count * 100) if cat.task_count > 0 else 0)
        categories_with_stats.append(cat)
    
    # Tâches sans catégorie
    uncategorized_tasks = Task.objects.filter(user=request.user, category__isnull=True)
    uncategorized_count = uncategorized_tasks.count()
    uncategorized_done = uncategorized_tasks.filter(done=True).count()
    uncategorized_pending = uncategorized_count - uncategorized_done
    uncategorized_progress = int((uncategorized_done / uncategorized_count * 100) if uncategorized_count > 0 else 0)
    
    # Total des tâches
    total_tasks = sum(cat.task_count for cat in categories_with_stats) + uncategorized_count
    
    return render(request, 'tasks/category_list.html', {
        'categories': categories_with_stats,
        'uncategorized_count': uncategorized_count,
        'uncategorized_done': uncategorized_done,
        'uncategorized_pending': uncategorized_pending,
        'uncategorized_progress': uncategorized_progress,
        'total_tasks': total_tasks,
    })


@login_required
def category_add(request):
    """
    Ajoute une nouvelle catégorie.
    """
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, f'Catégorie "{category.name}" créée!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'tasks/category_form.html', {
        'form': form,
        'action': 'Créer',
        'color_choices': CategoryForm.COLOR_CHOICES,
        'icon_choices': CategoryForm.ICON_CHOICES,
    })


@login_required
def category_edit(request, pk):
    """
    Modifie une catégorie existante.
    """
    category = get_object_or_404(Category, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, f'Catégorie "{category.name}" modifiée!')
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'tasks/category_form.html', {
        'form': form,
        'action': 'Modifier',
        'category': category,
        'color_choices': CategoryForm.COLOR_CHOICES,
        'icon_choices': CategoryForm.ICON_CHOICES,
    })


@login_required
def category_delete(request, pk):
    """
    Supprime une catégorie.
    """
    category = get_object_or_404(Category, pk=pk, user=request.user)
    name = category.name
    category.delete()
    messages.warning(request, f'Catégorie "{name}" supprimée.')
    return redirect('category_list')
