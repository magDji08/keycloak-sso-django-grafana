"""
Modèle Task pour la gestion des tâches.
Chaque tâche est liée à un utilisateur (géré par Keycloak).
"""
from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    """
    Modèle représentant une catégorie de tâches.
    """
    name = models.CharField(
        max_length=50,
        verbose_name="Nom de la catégorie"
    )
    color = models.CharField(
        max_length=7,
        default="#6366f1",
        verbose_name="Couleur (hex)"
    )
    icon = models.CharField(
        max_length=50,
        default="bi-folder",
        verbose_name="Icône Bootstrap"
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='categories',
        verbose_name="Utilisateur"
    )

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['name']
        unique_together = ['name', 'user']

    def __str__(self):
        return self.name


class Task(models.Model):
    """
    Modèle représentant une tâche.
    
    Attributs:
        - title: Le nom/titre de la tâche
        - description: Description détaillée
        - done: État de la tâche (terminée ou non)
        - priority: Priorité (low, medium, high)
        - category: Catégorie de la tâche
        - user: L'utilisateur propriétaire (créé automatiquement par OIDC)
        - due_date: Date d'échéance
        - created_at: Date de création
        - updated_at: Date de dernière modification
    """
    PRIORITY_CHOICES = [
        ('low', 'Basse'),
        ('medium', 'Moyenne'),
        ('high', 'Haute'),
    ]

    title = models.CharField(
        max_length=200,
        verbose_name="Titre de la tâche"
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Description"
    )
    done = models.BooleanField(
        default=False,
        verbose_name="Terminée"
    )
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='medium',
        verbose_name="Priorité"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tasks',
        verbose_name="Catégorie"
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name="Utilisateur"
    )
    due_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Date d'échéance"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date de création"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Date de modification"
    )

    class Meta:
        verbose_name = "Tâche"
        verbose_name_plural = "Tâches"
        ordering = ['-created_at']

    def __str__(self):
        status = "✓" if self.done else "○"
        return f"{status} {self.title}"
    
    @property
    def is_overdue(self):
        from django.utils import timezone
        if self.due_date and not self.done:
            return self.due_date < timezone.now().date()
        return False
