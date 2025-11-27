# Script de démarrage rapide du projet TaskManager + Keycloak
# À exécuter dans PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   TaskManager + Keycloak Setup        " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si Docker est en cours d'exécution
Write-Host "[1/5] Vérification de Docker..." -ForegroundColor Yellow
try {
    docker info | Out-Null
    Write-Host "  ✓ Docker est actif" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Docker n'est pas démarré. Veuillez lancer Docker Desktop." -ForegroundColor Red
    exit 1
}

# Démarrer Keycloak
Write-Host ""
Write-Host "[2/5] Démarrage de Keycloak..." -ForegroundColor Yellow
Set-Location -Path "v:\Master 2\Web Avance DEVOIR\Keycloak"
docker compose up -d
Start-Sleep -Seconds 5
Write-Host "  ✓ Keycloak démarré sur http://localhost:8080" -ForegroundColor Green
Write-Host "    → Admin: admin / admin" -ForegroundColor Gray

# Créer l'environnement virtuel Python
Write-Host ""
Write-Host "[3/5] Configuration de l'environnement Python..." -ForegroundColor Yellow
Set-Location -Path "v:\Master 2\Web Avance DEVOIR\Keycloak\TaskManager"

if (!(Test-Path "venv")) {
    Write-Host "  → Création de l'environnement virtuel..." -ForegroundColor Gray
    python -m venv venv
}

# Activer l'environnement
Write-Host "  → Activation de l'environnement..." -ForegroundColor Gray
& ".\venv\Scripts\Activate.ps1"

# Installer les dépendances
Write-Host "  → Installation des dépendances..." -ForegroundColor Gray
pip install -r requirements.txt -q
Write-Host "  ✓ Environnement Python prêt" -ForegroundColor Green

# Migrations Django
Write-Host ""
Write-Host "[4/5] Configuration de Django..." -ForegroundColor Yellow
python manage.py makemigrations --no-input
python manage.py migrate --no-input
Write-Host "  ✓ Base de données initialisée" -ForegroundColor Green

# Instructions finales
Write-Host ""
Write-Host "[5/5] Configuration de Keycloak requise..." -ForegroundColor Yellow
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   ÉTAPES MANUELLES REQUISES           " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Ouvrir http://localhost:8080" -ForegroundColor White
Write-Host "2. Se connecter avec admin / admin" -ForegroundColor White
Write-Host "3. Créer un Realm 'taskmanager'" -ForegroundColor White
Write-Host "4. Créer un Client 'django-taskmanager'" -ForegroundColor White
Write-Host "5. Copier le Client Secret dans settings.py" -ForegroundColor White
Write-Host "6. Créer un utilisateur de test" -ForegroundColor White
Write-Host ""
Write-Host "Voir README.md pour les instructions détaillées" -ForegroundColor Gray
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   DÉMARRER L'APPLICATION              " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Exécuter:" -ForegroundColor White
Write-Host "  python manage.py runserver" -ForegroundColor Yellow
Write-Host ""
Write-Host "Puis ouvrir http://localhost:8000" -ForegroundColor White
Write-Host ""
