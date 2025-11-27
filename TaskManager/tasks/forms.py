"""
Formulaires pour l'application de gestion des tâches.
"""
from django import forms
from .models import Task, Category


class TaskForm(forms.ModelForm):
    """
    Formulaire pour créer/modifier une tâche.
    """
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'category', 'due_date', 'done']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Que devez-vous faire ?',
                'autofocus': True,
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Ajouter une description (optionnel)',
                'rows': 3,
            }),
            'priority': forms.Select(attrs={
                'class': 'form-select',
            }),
            'category': forms.Select(attrs={
                'class': 'form-select',
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'done': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }
        labels = {
            'title': 'Titre',
            'description': 'Description',
            'priority': 'Priorité',
            'category': 'Catégorie',
            'due_date': 'Date d\'échéance',
            'done': 'Déjà terminée',
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields['category'].queryset = Category.objects.filter(user=user)


class CategoryForm(forms.ModelForm):
    """
    Formulaire pour créer/modifier une catégorie.
    """
    COLOR_CHOICES = [
        ('#6366f1', 'Indigo'),
        ('#8b5cf6', 'Violet'),
        ('#ec4899', 'Rose'),
        ('#ef4444', 'Rouge'),
        ('#f97316', 'Orange'),
        ('#eab308', 'Jaune'),
        ('#22c55e', 'Vert'),
        ('#14b8a6', 'Turquoise'),
        ('#3b82f6', 'Bleu'),
        ('#6b7280', 'Gris'),
    ]
    
    ICON_CHOICES = [
        ('bi-folder', 'Dossier'),
        ('bi-house', 'Maison'),
        ('bi-briefcase', 'Travail'),
        ('bi-book', 'Études'),
        ('bi-heart', 'Personnel'),
        ('bi-cart', 'Courses'),
        ('bi-gear', 'Paramètres'),
        ('bi-star', 'Important'),
        ('bi-calendar', 'Événement'),
        ('bi-people', 'Social'),
        ('bi-laptop', 'Tech'),
        ('bi-trophy', 'Objectifs'),
    ]

    color = forms.ChoiceField(
        choices=COLOR_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'color-radio'}),
        label='Couleur'
    )
    
    icon = forms.ChoiceField(
        choices=ICON_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'icon-radio'}),
        label='Icône'
    )

    class Meta:
        model = Category
        fields = ['name', 'color', 'icon']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de la catégorie',
            }),
        }
        labels = {
            'name': 'Nom',
        }


class QuickTaskForm(forms.Form):
    """
    Formulaire rapide pour ajouter une tâche.
    """
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg border-0 shadow-none',
            'placeholder': '+ Ajouter une tâche...',
            'autocomplete': 'off',
        })
    )
