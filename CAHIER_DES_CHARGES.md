# 📘 CAHIER DES CHARGES

## Système SSO Multi-Applications avec Keycloak
### Application TaskManager (Django) + Portail Grafana

---

**Version du document :** 2.0  
**Date de création :** 27 Novembre 2025  
**Dernière mise à jour :** 28 Novembre 2025  
**Auteur :** Étudiant Master 2 - Web Avancé  
**Groupe :** Groupe 1 – Gestion centralisée des identités avec Keycloak  
**Statut :** Document Final

---

## Table des matières

1. [Présentation du projet](#1-présentation-du-projet)
2. [Contexte et enjeux](#2-contexte-et-enjeux)
3. [Objectifs du projet](#3-objectifs-du-projet)
4. [Périmètre fonctionnel](#4-périmètre-fonctionnel)
5. [Spécifications techniques](#5-spécifications-techniques)
6. [Architecture du système](#6-architecture-du-système)
7. [Modèle de données](#7-modèle-de-données)
8. [Cas d'utilisation détaillés](#8-cas-dutilisation-détaillés)
9. [Interfaces utilisateur](#9-interfaces-utilisateur)
10. [Sécurité](#10-sécurité)
11. [Configuration et déploiement](#11-configuration-et-déploiement)
12. [Tests et validation](#12-tests-et-validation)
13. [Livrables](#13-livrables)
14. [Glossaire](#14-glossaire)

---

## 1. Présentation du projet

### 1.1 Titre du projet
**Système SSO Multi-Applications** - Authentification centralisée avec Keycloak entre une application Django (TaskManager) et un portail Grafana

### 1.2 Description générale
Ce projet implémente une **authentification unique (Single Sign-On)** avec **Keycloak** entre **deux applications web** :
- **TaskManager** : Application de gestion de tâches développée avec Django
- **Grafana** : Plateforme de visualisation et monitoring

Les deux applications utilisent le protocole **OpenID Connect (OIDC)** pour offrir une expérience d'authentification unique : l'utilisateur se connecte une seule fois via Keycloak et accède automatiquement aux deux applications.

### 1.3 Sujet du devoir
> **Groupe 1 – Gestion centralisée des identités avec Keycloak**
> 
> Objectif : Mettre en place une authentification unique (SSO) avec Keycloak entre **deux applications Web** (ex : une appli Django et un portail Grafana).

### 1.4 Parties prenantes

| Rôle | Description |
|------|-------------|
| **Développeur** | Étudiant Master 2 Web Avancé |
| **Encadrant** | Professeur du module Web Avancé |
| **Utilisateurs finaux** | Utilisateurs accédant aux deux applications |

### 1.5 Finalité pédagogique
Ce projet vise à démontrer la maîtrise des concepts suivants :
- ✅ Intégration d'un système d'authentification SSO
- ✅ Protocole OpenID Connect (OIDC)
- ✅ Configuration et administration de Keycloak
- ✅ **Authentification SSO entre DEUX applications distinctes**
- ✅ Développement d'une application Django sécurisée
- ✅ Configuration OAuth2/OIDC de Grafana

---

## 2. Contexte et enjeux

### 2.1 Problématique
Dans les systèmes d'information modernes, la gestion des identités et des accès devient critique. Les approches traditionnelles où chaque application gère ses propres utilisateurs et mots de passe présentent plusieurs inconvénients :

- **Multiplication des identifiants** : L'utilisateur doit mémoriser plusieurs couples login/mot de passe
- **Risques de sécurité** : Chaque application doit implémenter correctement la gestion des mots de passe
- **Maintenance complexe** : Difficulté de synchronisation des comptes entre applications
- **Expérience utilisateur dégradée** : Connexions multiples nécessaires

### 2.2 Solution proposée
L'utilisation d'un **Identity Provider (IdP)** centralisé comme Keycloak permet de :

| Avantage | Description |
|----------|-------------|
| **SSO (Single Sign-On)** | Une seule authentification pour accéder à toutes les applications |
| **Centralisation** | Gestion unifiée des utilisateurs, rôles et permissions |
| **Sécurité renforcée** | Protocoles standards (OIDC, OAuth 2.0), tokens JWT signés |
| **Scalabilité** | Facilité d'ajout de nouvelles applications |
| **Conformité** | Standards industriels reconnus |

### 2.3 Architecture Multi-Applications

```
┌──────────────────────────────────────────────────────────────────────────┐
│                    ARCHITECTURE SSO MULTI-APPLICATIONS                    │
└──────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │   NAVIGATEUR    │
                              │   (Utilisateur) │
                              └────────┬────────┘
                                       │
            ┌──────────────────────────┼──────────────────────────┐
            │                          │                          │
            ▼                          ▼                          ▼
 ┌────────────────────┐     ┌────────────────────┐     ┌────────────────────┐
 │                    │     │                    │     │                    │
 │   🐍 Django        │     │   🔐 Keycloak      │     │   📊 Grafana       │
 │   TaskManager      │     │   (IdP Central)    │     │   Dashboard        │
 │   Port: 8000       │     │   Port: 8080       │     │   Port: 3000       │
 │                    │     │                    │     │                    │
 │   Fonctionnalités: │     │   Realm:           │     │   Fonctionnalités: │
 │   • Tâches         │◄───►│   taskmanager      │◄───►│   • Dashboards     │
 │   • Catégories     │OIDC │                    │OAuth│   • Métriques      │
 │   • Filtres        │     │   Clients:         │     │   • Alertes        │
 │   • Priorités      │     │   • django-        │     │                    │
 │                    │     │     taskmanager    │     │                    │
 │   Client:          │     │   • grafana        │     │   Client:          │
 │   mozilla-django-  │     │                    │     │   Generic OAuth    │
 │   oidc             │     │   Session SSO      │     │                    │
 │                    │     │   partagée         │     │                    │
 └────────────────────┘     └────────────────────┘     └────────────────────┘
```

### 2.4 Enjeux techniques
- Comprendre le flux d'authentification OIDC (Authorization Code Flow)
- Configurer correctement la communication entre Django et Keycloak
- **Configurer Grafana avec OAuth2/OIDC**
- **Démontrer le SSO entre les deux applications**
- Implémenter une déconnexion globale (Single Logout)
- Sécuriser les échanges de tokens

---

## 3. Objectifs du projet

### 3.1 Objectif principal
Développer une application web fonctionnelle de gestion des tâches où l'authentification est **entièrement déléguée** à Keycloak via le protocole OpenID Connect.

### 3.2 Objectifs spécifiques

#### 3.2.1 Objectifs fonctionnels
| ID | Objectif | Priorité |
|----|----------|----------|
| OF1 | Permettre à un utilisateur de se connecter via Keycloak | Haute |
| OF2 | Afficher la liste des tâches de l'utilisateur connecté | Haute |
| OF3 | Permettre l'ajout d'une nouvelle tâche | Haute |
| OF4 | Permettre de marquer une tâche comme terminée | Moyenne |
| OF5 | Permettre la suppression d'une tâche | Moyenne |
| OF6 | Implémenter la déconnexion globale SSO | Haute |
| OF7 | Protéger toutes les pages avec authentification | Haute |
| **OF8** | **Gérer les catégories de tâches** | **Haute** |
| **OF9** | **Filtrer les tâches par statut/priorité/catégorie** | **Moyenne** |
| **OF10** | **Accès SSO à Grafana sans re-authentification** | **Haute** |

#### 3.2.2 Objectifs techniques
| ID | Objectif | Priorité |
|----|----------|----------|
| OT1 | Installer et configurer Keycloak via Docker | Haute |
| OT2 | Créer un realm dédié dans Keycloak | Haute |
| OT3 | Configurer un client OIDC pour Django | Haute |
| OT4 | Intégrer mozilla-django-oidc | Haute |
| OT5 | Implémenter l'auto-provisioning des utilisateurs | Moyenne |
| OT6 | Gérer les tokens JWT (access, id, refresh) | Haute |
| **OT7** | **Configurer Grafana avec OAuth2/OIDC** | **Haute** |
| **OT8** | **Créer un client Keycloak pour Grafana** | **Haute** |
| **OT9** | **Déployer Grafana via Docker Compose** | **Haute** |

#### 3.2.3 Objectifs pédagogiques
| ID | Objectif |
|----|----------|
| OP1 | Comprendre le fonctionnement du protocole OIDC |
| OP2 | Maîtriser la configuration de Keycloak |
| OP3 | Comprendre la différence entre authentification locale et SSO |
| OP4 | Savoir sécuriser une application web avec un IdP externe |
| OP5 | Documenter et expliquer une architecture SSO |
| **OP6** | **Démontrer le SSO entre plusieurs applications** |

---

## 4. Périmètre fonctionnel

### 4.1 Fonctionnalités incluses (IN SCOPE)

#### 4.1.1 Module Authentification
| Fonctionnalité | Description |
|----------------|-------------|
| **Login SSO** | Connexion via la page de login Keycloak |
| **Redirection automatique** | Redirection vers Keycloak si non authentifié |
| **Récupération des informations** | Extraction des claims OIDC (username, email, nom) |
| **Création automatique** | Auto-provisioning de l'utilisateur Django au premier login |
| **Logout global** | Déconnexion de Django ET de Keycloak |
| **Protection des routes** | Décorateur @login_required sur toutes les vues |

#### 4.1.2 Module Gestion des Tâches
| Fonctionnalité | Description |
|----------------|-------------|
| **Liste des tâches** | Affichage de toutes les tâches de l'utilisateur |
| **Ajout de tâche** | Formulaire de création avec titre, priorité, catégorie, date d'échéance |
| **Modification d'état** | Basculer entre "en cours" et "terminée" |
| **Suppression** | Supprimer une tâche existante |
| **Isolation des données** | Chaque utilisateur ne voit que ses propres tâches |
| **Catégories** | Organisation des tâches par catégories personnalisées |
| **Filtres** | Filtrage par statut, priorité et catégorie |
| **Priorités** | Gestion des niveaux de priorité (basse, moyenne, haute) |

#### 4.1.3 Module Catégories
| Fonctionnalité | Description |
|----------------|-------------|
| **Liste des catégories** | Affichage des catégories de l'utilisateur |
| **Création catégorie** | Formulaire avec nom, couleur et icône |
| **Modification catégorie** | Édition des catégories existantes |
| **Suppression catégorie** | Supprimer une catégorie |
| **Personnalisation** | Choix de couleurs et icônes prédéfinies |

#### 4.1.4 Module Interface Utilisateur
| Fonctionnalité | Description |
|----------------|-------------|
| **Page d'accueil** | Présentation de l'application et bouton de connexion |
| **Tableau de bord** | Liste des tâches avec statistiques |
| **Navigation** | Menu avec liens et informations utilisateur |
| **Messages flash** | Notifications de succès/erreur |
| **Design responsive** | Interface adaptée mobile/desktop (Bootstrap 5) |
| **Animations** | Transitions fluides et effets visuels (Animate.css) |
| **Icônes** | Bootstrap Icons pour les actions |

#### 4.1.5 Module Grafana (2ème Application)
| Fonctionnalité | Description |
|----------------|-------------|
| **Authentification SSO** | Login automatique via Keycloak |
| **Dashboards** | Accès aux tableaux de bord Grafana |
| **Création utilisateur** | Auto-provisioning depuis Keycloak |
| **Session partagée** | Même session SSO que Django |

### 4.2 Fonctionnalités exclues (OUT OF SCOPE)

| Fonctionnalité | Raison de l'exclusion |
|----------------|----------------------|
| Gestion des rôles/permissions avancés | Hors périmètre pédagogique |
| Édition du profil utilisateur | Géré par Keycloak |
| Inscription des utilisateurs | Géré par Keycloak |
| Réinitialisation de mot de passe | Géré par Keycloak |
| API REST | Non requis pour la démonstration |
| Application mobile | Hors périmètre |
| Partage de tâches entre utilisateurs | Complexité additionnelle |
| ~~Catégorisation des tâches~~ | ✅ **Implémenté** |
| ~~Dates d'échéance~~ | ✅ **Implémenté** |
| Notifications push | Hors périmètre |

### 4.3 Contraintes

| Type | Contrainte |
|------|------------|
| **Technique** | Utilisation obligatoire de Django et Keycloak |
| **Protocole** | OpenID Connect uniquement (pas SAML) |
| **Base de données** | SQLite pour la simplicité |
| **Environnement** | Développement local uniquement |
| **Délai** | Projet à réaliser dans le cadre du cours |

---

## 5. Spécifications techniques

### 5.1 Stack technologique

| Composant | Technologie | Version |
|-----------|-------------|---------|
| **Backend** | Django | 4.2+ |
| **Langage** | Python | 3.10+ |
| **Identity Provider** | Keycloak | 22.0+ |
| **Conteneurisation** | Docker | 20.0+ |
| **Client OIDC Django** | mozilla-django-oidc | 4.0+ |
| **Base de données** | SQLite | 3.x |
| **Frontend** | HTML5 + Bootstrap | 5.3 |
| **Animations** | Animate.css | 4.1 |
| **Police** | Google Fonts (Inter) | - |
| **Icônes** | Bootstrap Icons | 1.11 |
| **2ème Application** | Grafana | 10.2.0 |

### 5.2 Dépendances Python

```
Django>=4.2,<5.0
mozilla-django-oidc>=4.0.0
python-jose>=3.3.0
requests>=2.31.0
```

### 5.3 Configuration réseau

| Service | Host | Port | Description |
|---------|------|------|-------------|
| Django | localhost | 8000 | Application TaskManager |
| Keycloak | localhost | 8080 | Serveur d'identité (IdP) |
| **Grafana** | **localhost** | **3000** | **Dashboard & Monitoring** |

### 5.4 Endpoints OIDC Keycloak

| Endpoint | URL |
|----------|-----|
| Authorization | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/auth` |
| Token | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/token` |
| UserInfo | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/userinfo` |
| Logout | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/logout` |
| JWKS | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/certs` |

### 5.5 Configuration du Client OIDC Django

| Paramètre | Valeur |
|-----------|--------|
| Client ID | `django-taskmanager` |
| Client Protocol | `openid-connect` |
| Access Type | `confidential` |
| Valid Redirect URIs | `http://localhost:8000/*`, `http://127.0.0.1:8000/*` |
| Valid Post Logout Redirect URIs | `http://localhost:8000/*`, `http://127.0.0.1:8000/*` |
| Web Origins | `http://localhost:8000`, `http://127.0.0.1:8000` |

### 5.6 Configuration du Client OAuth Grafana

| Paramètre | Valeur |
|-----------|--------|
| Client ID | `grafana` |
| Client Protocol | `openid-connect` |
| Access Type | `confidential` |
| Valid Redirect URIs | `http://localhost:3000/*` |
| Valid Post Logout Redirect URIs | `http://localhost:3000/*` |
| Web Origins | `http://localhost:3000` |

---

## 6. Architecture du système

### 6.1 Vue d'ensemble

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                            ARCHITECTURE GLOBALE                              │
│                         TaskManager + Keycloak SSO                           │
└─────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │                 │
                              │   NAVIGATEUR    │
                              │   (Utilisateur) │
                              │                 │
                              └────────┬────────┘
                                       │
                    ┌──────────────────┼──────────────────┐
                    │                  │                  │
                    ▼                  │                  ▼
         ┌───────────────────┐         │       ┌───────────────────┐
         │                   │         │       │                   │
         │   DJANGO APP      │◄────────┼──────►│    KEYCLOAK       │
         │   (Port 8000)     │  OIDC   │       │   (Port 8080)     │
         │                   │         │       │                   │
         │ ┌───────────────┐ │         │       │ ┌───────────────┐ │
         │ │ TaskManager   │ │         │       │ │ Realm:        │ │
         │ │ Application   │ │         │       │ │ taskmanager   │ │
         │ └───────────────┘ │         │       │ └───────────────┘ │
         │                   │         │       │                   │
         │ ┌───────────────┐ │         │       │ ┌───────────────┐ │
         │ │ mozilla-      │ │         │       │ │ Client:       │ │
         │ │ django-oidc   │ │         │       │ │ django-       │ │
         │ └───────────────┘ │         │       │ │ taskmanager   │ │
         │                   │         │       │ └───────────────┘ │
         └─────────┬─────────┘         │       └───────────────────┘
                   │                   │
                   ▼                   │
         ┌───────────────────┐         │
         │                   │         │
         │   SQLite DB       │         │
         │                   │         │
         │ • Users (sync)    │◄────────┘
         │ • Tasks           │   Auto-provisioning
         │                   │
         └───────────────────┘
```

### 6.2 Flux d'authentification (Authorization Code Flow)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      FLUX OPENID CONNECT DÉTAILLÉ                            │
└─────────────────────────────────────────────────────────────────────────────┘

  UTILISATEUR              DJANGO (RP)                    KEYCLOAK (OP)
       │                        │                              │
       │ 1. GET /tasks/         │                              │
       │───────────────────────>│                              │
       │                        │                              │
       │ 2. 302 Redirect        │                              │
       │    → /oidc/authenticate│                              │
       │<───────────────────────│                              │
       │                        │                              │
       │ 3. GET /oidc/authenticate                             │
       │───────────────────────>│                              │
       │                        │                              │
       │ 4. 302 Redirect to Keycloak                           │
       │    → /realms/taskmanager/protocol/openid-connect/auth │
       │    ?response_type=code                                │
       │    &client_id=django-taskmanager                      │
       │    &redirect_uri=http://localhost:8000/oidc/callback/ │
       │    &scope=openid email profile                        │
       │    &state=<random>                                    │
       │<───────────────────────│                              │
       │                        │                              │
       │ 5. GET /auth ──────────────────────────────────────────>
       │                        │                              │
       │ 6. 200 OK (Page de login Keycloak)                    │
       │<──────────────────────────────────────────────────────│
       │                        │                              │
       │ 7. POST credentials ───────────────────────────────────>
       │    (username + password)                              │
       │                        │                              │
       │ 8. 302 Redirect to Django                             │
       │    → /oidc/callback/?code=<AUTH_CODE>&state=<state>   │
       │<──────────────────────────────────────────────────────│
       │                        │                              │
       │ 9. GET /oidc/callback/ │                              │
       │───────────────────────>│                              │
       │                        │                              │
       │                        │ 10. POST /token              │
       │                        │     code=<AUTH_CODE>         │
       │                        │     client_id=...            │
       │                        │     client_secret=...        │
       │                        │     grant_type=authorization_code
       │                        │─────────────────────────────>│
       │                        │                              │
       │                        │ 11. 200 OK                   │
       │                        │     {                        │
       │                        │       "access_token": "...", │
       │                        │       "id_token": "...",     │
       │                        │       "refresh_token": "..." │
       │                        │     }                        │
       │                        │<─────────────────────────────│
       │                        │                              │
       │                        │ 12. GET /userinfo            │
       │                        │     Authorization: Bearer <token>
       │                        │─────────────────────────────>│
       │                        │                              │
       │                        │ 13. 200 OK                   │
       │                        │     {                        │
       │                        │       "sub": "...",          │
       │                        │       "email": "...",        │
       │                        │       "preferred_username"   │
       │                        │     }                        │
       │                        │<─────────────────────────────│
       │                        │                              │
       │                        │ 14. Créer/Mettre à jour User │
       │                        │     Créer Session Django     │
       │                        │                              │
       │ 15. 302 Redirect       │                              │
       │     → /tasks/          │                              │
       │     Set-Cookie: sessionid=...                         │
       │<───────────────────────│                              │
       │                        │                              │
       │ 16. GET /tasks/        │                              │
       │     Cookie: sessionid  │                              │
       │───────────────────────>│                              │
       │                        │                              │
       │ 17. 200 OK             │                              │
       │     (Liste des tâches) │                              │
       │<───────────────────────│                              │
```

### 6.3 Flux de déconnexion (Single Logout)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           FLUX LOGOUT SSO                                    │
└─────────────────────────────────────────────────────────────────────────────┘

  UTILISATEUR              DJANGO                         KEYCLOAK
       │                        │                              │
       │ 1. GET /oidc/logout    │                              │
       │───────────────────────>│                              │
       │                        │                              │
       │                        │ 2. Destruction session       │
       │                        │    Django locale             │
       │                        │                              │
       │ 3. 302 Redirect to Keycloak                           │
       │    → /realms/taskmanager/protocol/openid-connect/logout
       │    ?id_token_hint=<id_token>                          │
       │    &post_logout_redirect_uri=http://localhost:8000/   │
       │    &client_id=django-taskmanager                      │
       │<───────────────────────│                              │
       │                        │                              │
       │ 4. GET /logout ────────────────────────────────────────>
       │                        │                              │
       │                        │ 5. Destruction session       │
       │                        │    SSO globale Keycloak      │
       │                        │                              │
       │ 6. 302 Redirect to Django                             │
       │    → / (page d'accueil)                               │
       │<──────────────────────────────────────────────────────│
       │                        │                              │
       │ 7. GET /               │                              │
       │───────────────────────>│                              │
       │                        │                              │
       │ 8. 200 OK              │                              │
       │    (Page d'accueil, déconnecté)                       │
       │<───────────────────────│                              │
```

### 6.4 Structure des fichiers du projet

```
Keycloak/
│
├── docker-compose.yml              # Configuration Docker (Keycloak + Grafana)
├── CAHIER_DES_CHARGES.md          # Ce document
├── README.md                       # Guide d'installation
├── ARCHITECTURE.md                 # Schémas techniques
├── GUIDE_SSO_COMPLET.md           # Guide SSO multi-applications
├── setup.ps1                       # Script d'installation
├── .gitignore                      # Fichiers ignorés Git
│
└── TaskManager/                    # Application Django
    │
    ├── manage.py                   # Script Django
    ├── requirements.txt            # Dépendances Python
    ├── db.sqlite3                  # Base de données SQLite
    ├── README.md                   # README application
    │
    ├── taskmanager/                # Configuration Django
    │   ├── __init__.py
    │   ├── settings.py             # Paramètres (OIDC config)
    │   ├── urls.py                 # Routes principales
    │   ├── wsgi.py                 # Point d'entrée WSGI
    │   └── asgi.py                 # Point d'entrée ASGI
    │
    ├── tasks/                      # Application métier
    │   ├── __init__.py
    │   ├── admin.py                # Administration Django
    │   ├── apps.py                 # Configuration app
    │   ├── forms.py                # Formulaires (Task, Category)
    │   ├── models.py               # Modèles (Task, Category)
    │   ├── oidc.py                 # Configuration logout OIDC
    │   ├── urls.py                 # Routes tâches
    │   ├── views.py                # Vues/Contrôleurs
    │   └── migrations/             # Migrations BDD
    │
    ├── templates/                  # Templates HTML
    │   ├── base.html               # Template de base (moderne)
    │   ├── home.html               # Page d'accueil
    │   └── tasks/
    │       ├── task_list.html      # Liste des tâches
    │       ├── task_form.html      # Formulaire tâche
    │       ├── category_list.html  # Liste des catégories
    │       └── category_form.html  # Formulaire catégorie
    │
    └── static/                     # Fichiers statiques
        └── css/
            └── style.css           # Styles personnalisés
```

---

## 7. Modèle de données

### 7.1 Diagramme Entité-Relation

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          MODÈLE DE DONNÉES                                   │
└─────────────────────────────────────────────────────────────────────────────┘

                         ┌──────────────────────────────┐
                         │     KEYCLOAK USER            │
                         │   (Realm: taskmanager)       │
                         ├──────────────────────────────┤
                         │    id          : UUID        │
                         │    username    : STRING      │
                         │    email       : STRING      │
                         │    firstName   : STRING      │
                         │    lastName    : STRING      │
                         └────────────┬─────────────────┘
                                      │ Auto-provisioning
                                      ▼
┌──────────────────────────────┐         ┌──────────────────────────────┐
│          USER                │         │         CATEGORY             │
│      (auth_user)             │         │     (tasks_category)         │
├──────────────────────────────┤         ├──────────────────────────────┤
│ PK │ id          : INTEGER   │◄────────│ PK │ id          : INTEGER   │
│    │ username    : VARCHAR   │    1:N  │    │ name        : VARCHAR   │
│    │ email       : VARCHAR   │         │ FK │ user_id     : INTEGER   │
│    │ first_name  : VARCHAR   │         │    │ color       : VARCHAR   │
│    │ last_name   : VARCHAR   │         │    │ icon        : VARCHAR   │
│    │ is_active   : BOOLEAN   │         └──────────────────────────────┘
│    │ date_joined : DATETIME  │                      │
└──────────────┬───────────────┘                      │ 1:N (optional)
               │                                      │
               │ 1:N                                  ▼
               ▼                     ┌──────────────────────────────┐
┌──────────────────────────────────────────────────────────────────┐
│                           TASK                                    │
│                       (tasks_task)                                │
├──────────────────────────────────────────────────────────────────┤
│ PK │ id          : INTEGER      │ priority    : VARCHAR          │
│ FK │ user_id     : INTEGER      │ description : TEXT             │
│    │ title       : VARCHAR      │ due_date    : DATE (nullable)  │
│    │ done        : BOOLEAN      │                                │
│ FK │ category_id : INTEGER      │                                │
│    │ created_at  : DATETIME     │                                │
│    │ updated_at  : DATETIME     │                                │
└──────────────────────────────────────────────────────────────────┘
```

### 7.2 Description des entités

#### 7.2.1 User (Django auth_user)
| Champ | Type | Contraintes | Description |
|-------|------|-------------|-------------|
| id | INTEGER | PK, AUTO_INCREMENT | Identifiant unique |
| username | VARCHAR(150) | UNIQUE, NOT NULL | Nom d'utilisateur (depuis Keycloak) |
| email | VARCHAR(254) | | Adresse email |
| password | VARCHAR(128) | | Non utilisé (auth via Keycloak) |
| first_name | VARCHAR(150) | | Prénom |
| last_name | VARCHAR(150) | | Nom de famille |
| is_active | BOOLEAN | DEFAULT TRUE | Compte actif |
| is_staff | BOOLEAN | DEFAULT FALSE | Accès admin |
| date_joined | DATETIME | AUTO_NOW_ADD | Date de création |

#### 7.2.2 Category (tasks_category)
| Champ | Type | Contraintes | Description |
|-------|------|-------------|-------------|
| id | INTEGER | PK, AUTO_INCREMENT | Identifiant unique |
| name | VARCHAR(100) | NOT NULL | Nom de la catégorie |
| color | VARCHAR(20) | NOT NULL | Couleur (ex: blue, green, red) |
| icon | VARCHAR(50) | NOT NULL | Icône Bootstrap (ex: bi-briefcase) |
| user_id | INTEGER | FK(User), NOT NULL | Propriétaire de la catégorie |

#### 7.2.3 Task (tasks_task)
| Champ | Type | Contraintes | Description |
|-------|------|-------------|-------------|
| id | INTEGER | PK, AUTO_INCREMENT | Identifiant unique |
| title | VARCHAR(200) | NOT NULL | Titre de la tâche |
| description | TEXT | | Description détaillée |
| done | BOOLEAN | DEFAULT FALSE | État (terminée ou non) |
| priority | VARCHAR(10) | DEFAULT 'medium' | Priorité (low, medium, high) |
| due_date | DATE | NULL | Date d'échéance |
| user_id | INTEGER | FK(User), NOT NULL | Propriétaire de la tâche |
| category_id | INTEGER | FK(Category), NULL | Catégorie associée |
| created_at | DATETIME | AUTO_NOW_ADD | Date de création |
| updated_at | DATETIME | AUTO_NOW | Date de modification |

### 7.3 Définition du modèle Django

```python
# tasks/models.py

from django.db import models
from django.contrib.auth.models import User


class Task(models.Model):
    """
    Modèle représentant une tâche utilisateur.
    """
    title = models.CharField(
        max_length=200,
        verbose_name="Titre de la tâche"
    )
    done = models.BooleanField(
        default=False,
        verbose_name="Terminée"
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name="Utilisateur"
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
```

---

## 8. Cas d'utilisation détaillés

### 8.1 Diagramme des cas d'utilisation

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      DIAGRAMME DES CAS D'UTILISATION                         │
└─────────────────────────────────────────────────────────────────────────────┘

                                    ┌─────────────────────────────┐
                                    │                             │
                                    │      <<system>>             │
                                    │      TaskManager            │
                                    │                             │
     ┌──────────┐                   │  ┌─────────────────────┐   │
     │          │                   │  │                     │   │
     │          │───────────────────┼──│  UC1: Se connecter  │   │
     │          │                   │  │      via Keycloak   │   │
     │          │                   │  └─────────────────────┘   │
     │          │                   │                             │
     │          │                   │  ┌─────────────────────┐   │
     │ Utilisateur│─────────────────┼──│  UC2: Voir ses      │   │
     │          │                   │  │      tâches         │   │
     │          │                   │  └─────────────────────┘   │
     │          │                   │                             │
     │          │                   │  ┌─────────────────────┐   │
     │          │───────────────────┼──│  UC3: Ajouter une   │   │
     │          │                   │  │      tâche          │   │
     │          │                   │  └─────────────────────┘   │
     │          │                   │                             │
     │          │                   │  ┌─────────────────────┐   │
     │          │───────────────────┼──│  UC4: Marquer une   │   │
     │          │                   │  │      tâche terminée │   │
     │          │                   │  └─────────────────────┘   │
     │          │                   │                             │
     │          │                   │  ┌─────────────────────┐   │
     │          │───────────────────┼──│  UC5: Supprimer     │   │
     │          │                   │  │      une tâche      │   │
     │          │                   │  └─────────────────────┘   │
     │          │                   │                             │
     │          │                   │  ┌─────────────────────┐   │
     └──────────┘───────────────────┼──│  UC6: Se            │   │
                                    │  │      déconnecter    │   │
                                    │  └─────────────────────┘   │
                                    │                             │
                                    └─────────────────────────────┘
```

### 8.2 UC1 : Se connecter via Keycloak

| Élément | Description |
|---------|-------------|
| **Nom** | Se connecter via Keycloak |
| **Acteur** | Utilisateur |
| **Préconditions** | - L'utilisateur possède un compte Keycloak<br>- Keycloak est accessible<br>- L'utilisateur n'est pas connecté |
| **Déclencheur** | L'utilisateur clique sur "Connexion" ou accède à une page protégée |

**Scénario nominal :**
1. L'utilisateur accède à l'application ou clique sur "Connexion"
2. Le système détecte l'absence de session valide
3. Le système redirige vers Keycloak
4. Keycloak affiche la page de login
5. L'utilisateur saisit ses identifiants
6. Keycloak valide les identifiants
7. Keycloak redirige vers Django avec un code d'autorisation
8. Django échange le code contre des tokens
9. Django crée/met à jour l'utilisateur local
10. Django crée une session
11. L'utilisateur est redirigé vers la page des tâches

**Scénarios alternatifs :**
- **4a.** Session SSO active : Keycloak ne demande pas les identifiants, redirige directement
- **6a.** Identifiants invalides : Keycloak affiche un message d'erreur

**Postconditions :**
- L'utilisateur est authentifié
- Une session Django est créée
- L'utilisateur local existe dans la base

---

### 8.3 UC2 : Voir ses tâches

| Élément | Description |
|---------|-------------|
| **Nom** | Voir ses tâches |
| **Acteur** | Utilisateur authentifié |
| **Préconditions** | L'utilisateur est connecté |
| **Déclencheur** | L'utilisateur accède à /tasks/ |

**Scénario nominal :**
1. L'utilisateur accède à la page des tâches
2. Le système vérifie l'authentification
3. Le système récupère les tâches de l'utilisateur
4. Le système affiche la liste avec statistiques

**Postconditions :**
- La liste des tâches est affichée
- Les statistiques (total, terminées, en cours) sont visibles

---

### 8.4 UC3 : Ajouter une tâche

| Élément | Description |
|---------|-------------|
| **Nom** | Ajouter une tâche |
| **Acteur** | Utilisateur authentifié |
| **Préconditions** | L'utilisateur est connecté |
| **Déclencheur** | L'utilisateur clique sur "Nouvelle tâche" |

**Scénario nominal :**
1. L'utilisateur clique sur "Nouvelle tâche"
2. Le système affiche le formulaire
3. L'utilisateur saisit le titre
4. L'utilisateur valide le formulaire
5. Le système crée la tâche avec user = utilisateur courant
6. Le système affiche un message de succès
7. L'utilisateur est redirigé vers la liste

**Scénarios alternatifs :**
- **4a.** Titre vide : Le système affiche une erreur de validation

**Postconditions :**
- Une nouvelle tâche est créée
- La tâche est associée à l'utilisateur courant

---

### 8.5 UC4 : Marquer une tâche terminée

| Élément | Description |
|---------|-------------|
| **Nom** | Marquer une tâche terminée/non terminée |
| **Acteur** | Utilisateur authentifié |
| **Préconditions** | L'utilisateur est connecté et possède au moins une tâche |
| **Déclencheur** | L'utilisateur clique sur le bouton de statut |

**Scénario nominal :**
1. L'utilisateur clique sur le bouton de statut d'une tâche
2. Le système vérifie que la tâche appartient à l'utilisateur
3. Le système inverse l'état (done = !done)
4. Le système affiche un message de confirmation
5. La liste est mise à jour

**Postconditions :**
- L'état de la tâche est inversé
- Les statistiques sont mises à jour

---

### 8.6 UC5 : Supprimer une tâche

| Élément | Description |
|---------|-------------|
| **Nom** | Supprimer une tâche |
| **Acteur** | Utilisateur authentifié |
| **Préconditions** | L'utilisateur est connecté et possède au moins une tâche |
| **Déclencheur** | L'utilisateur clique sur "Supprimer" |

**Scénario nominal :**
1. L'utilisateur clique sur l'icône de suppression
2. Le système demande confirmation (JavaScript)
3. L'utilisateur confirme
4. Le système vérifie que la tâche appartient à l'utilisateur
5. Le système supprime la tâche
6. Le système affiche un message de confirmation

**Scénarios alternatifs :**
- **3a.** L'utilisateur annule : Aucune action

**Postconditions :**
- La tâche est supprimée de la base
- La liste est mise à jour

---

### 8.7 UC6 : Se déconnecter

| Élément | Description |
|---------|-------------|
| **Nom** | Se déconnecter (Logout SSO) |
| **Acteur** | Utilisateur authentifié |
| **Préconditions** | L'utilisateur est connecté |
| **Déclencheur** | L'utilisateur clique sur "Déconnexion" |

**Scénario nominal :**
1. L'utilisateur clique sur "Déconnexion"
2. Django détruit la session locale
3. Django redirige vers l'endpoint de logout Keycloak
4. Keycloak détruit la session SSO
5. Keycloak redirige vers la page d'accueil
6. L'utilisateur voit la page d'accueil (déconnecté)

**Postconditions :**
- La session Django est détruite
- La session Keycloak est détruite
- L'utilisateur doit se reconnecter pour accéder aux tâches

---

## 9. Interfaces utilisateur

### 9.1 Maquettes des écrans

#### 9.1.1 Page d'accueil (non connecté)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ ☐ TaskManager                                              [Connexion]      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                        ╔═══════════════════════════════╗                    │
│                        ║                               ║                    │
│                        ║     ☐ TaskManager             ║                    │
│                        ║                               ║                    │
│                        ║  Application de gestion des   ║                    │
│                        ║  tâches avec SSO Keycloak     ║                    │
│                        ║                               ║                    │
│                        ║  [Se connecter avec Keycloak] ║                    │
│                        ║                               ║                    │
│                        ╚═══════════════════════════════╝                    │
│                                                                             │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐             │
│  │  🔐 SSO         │  │  🔑 OIDC        │  │  ✓ Tâches       │             │
│  │                 │  │                 │  │                 │             │
│  │ Authentification│  │ Protocole       │  │ Gérez vos       │             │
│  │ unique          │  │ standard        │  │ tâches          │             │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘             │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│ 🔒 Authentification sécurisée par Keycloak SSO                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 9.1.2 Page de login Keycloak

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│                                                                             │
│                        ╔═══════════════════════════════╗                    │
│                        ║         KEYCLOAK              ║                    │
│                        ║                               ║                    │
│                        ║  ┌─────────────────────────┐  ║                    │
│                        ║  │ Username or email       │  ║                    │
│                        ║  └─────────────────────────┘  ║                    │
│                        ║                               ║                    │
│                        ║  ┌─────────────────────────┐  ║                    │
│                        ║  │ Password          ●●●●● │  ║                    │
│                        ║  └─────────────────────────┘  ║                    │
│                        ║                               ║                    │
│                        ║        [Sign In]              ║                    │
│                        ║                               ║                    │
│                        ╚═══════════════════════════════╝                    │
│                                                                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 9.1.3 Liste des tâches (connecté)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ ☐ TaskManager    [Mes Tâches] [Ajouter]              👤 testuser ▼         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                        ☐ Mes Tâches              [+ Nouvelle Tâche]         │
│                                                                             │
│  ┌───────────┐    ┌───────────┐    ┌───────────┐                           │
│  │     3     │    │     1     │    │     2     │                           │
│  │   Total   │    │ Terminées │    │ En cours  │                           │
│  └───────────┘    └───────────┘    └───────────┘                           │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ ☐ Liste des tâches                                                   │   │
│  ├─────────────────────────────────────────────────────────────────────┤   │
│  │ [✓] Faire les courses                    27/11/2025 10:30    [🗑]   │   │
│  │ [○] Terminer le projet Django            27/11/2025 09:15    [🗑]   │   │
│  │ [○] Préparer la présentation             27/11/2025 08:00    [🗑]   │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  Connecté en tant que testuser via Keycloak SSO                            │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│ 🔒 Authentification sécurisée par Keycloak SSO                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 9.1.4 Formulaire d'ajout de tâche

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ ☐ TaskManager    [Mes Tâches] [Ajouter]              👤 testuser ▼         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                     ┌─────────────────────────────────┐                     │
│                     │  ➕ Ajouter une Tâche           │                     │
│                     ├─────────────────────────────────┤                     │
│                     │                                 │                     │
│                     │  Titre de la tâche              │                     │
│                     │  ┌───────────────────────────┐  │                     │
│                     │  │ Entrez le titre...        │  │                     │
│                     │  └───────────────────────────┘  │                     │
│                     │                                 │                     │
│                     │  ☐ Déjà terminée                │                     │
│                     │                                 │                     │
│                     │  [Annuler]        [Ajouter]     │                     │
│                     │                                 │                     │
│                     └─────────────────────────────────┘                     │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│ 🔒 Authentification sécurisée par Keycloak SSO                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 9.2 Charte graphique

| Élément | Spécification |
|---------|---------------|
| **Framework CSS** | Bootstrap 5.3 |
| **Police** | System fonts (Bootstrap default) |
| **Couleur primaire** | #667eea (violet) |
| **Couleur secondaire** | #764ba2 (violet foncé) |
| **Couleur succès** | #198754 (vert Bootstrap) |
| **Couleur danger** | #dc3545 (rouge Bootstrap) |
| **Couleur warning** | #ffc107 (jaune Bootstrap) |
| **Icônes** | Bootstrap Icons |
| **Responsive** | Oui (mobile-first) |

---

## 10. Sécurité

### 10.1 Mesures de sécurité implémentées

| Mesure | Description | Implémentation |
|--------|-------------|----------------|
| **Authentification déléguée** | Pas de gestion de mots de passe dans Django | Keycloak OIDC |
| **Tokens JWT signés** | Vérification cryptographique | RS256 (asymétrique) |
| **CSRF Protection** | Protection contre les attaques CSRF | Django middleware |
| **Session sécurisée** | Cookies HttpOnly | Django sessions |
| **Validation state** | Protection contre les attaques CSRF OIDC | mozilla-django-oidc |
| **Isolation des données** | Utilisateur ne voit que ses tâches | Filtrage par user |
| **Redirection sécurisée** | Validation des URIs de redirection | Config Keycloak |

### 10.2 Configuration de sécurité Keycloak

```
Client: django-taskmanager
├── Access Type: confidential (secret requis)
├── Standard Flow Enabled: ON
├── Direct Access Grants: OFF (pas de password grant)
├── Valid Redirect URIs: whitelist explicite
├── Web Origins: CORS configuré
└── Client Secret: généré aléatoirement
```

### 10.3 Bonnes pratiques

| Pratique | Statut | Note |
|----------|--------|------|
| HTTPS en production | ⚠️ À configurer | Indispensable en prod |
| Rotation des secrets | ⚠️ Manuel | Recommandé périodiquement |
| Logs d'authentification | ✅ Keycloak | Console admin |
| Expiration des tokens | ✅ Configuré | Access token : 5 min |
| Refresh token | ✅ Supporté | Rafraîchissement automatique |

### 10.4 Recommandations pour la production

1. **Activer HTTPS** sur Django et Keycloak
2. **Utiliser des secrets forts** (générés aléatoirement)
3. **Configurer OIDC_VERIFY_SSL = True**
4. **Limiter les redirect URIs** (pas de wildcards)
5. **Activer les logs d'audit** Keycloak
6. **Configurer le rate limiting**
7. **Mettre en place un reverse proxy** (nginx)

---

## 11. Configuration et déploiement

### 11.1 Prérequis d'installation

| Logiciel | Version minimale | Vérification |
|----------|------------------|--------------|
| Python | 3.10+ | `python --version` |
| Docker | 20.0+ | `docker --version` |
| Docker Compose | 2.0+ | `docker compose version` |
| Git | 2.0+ | `git --version` |

### 11.2 Procédure d'installation

#### Étape 1 : Cloner/Obtenir le projet
```powershell
cd "V:\Master 2\Web Avance DEVOIR\Keycloak"
```

#### Étape 2 : Lancer Keycloak
```powershell
docker compose up -d
```

#### Étape 3 : Configurer Keycloak
1. Accéder à http://localhost:8080
2. Se connecter avec admin/admin
3. Créer le realm `taskmanager`
4. Créer le client `django-taskmanager`
5. Créer un utilisateur de test
6. Copier le Client Secret

#### Étape 4 : Configurer Django
```powershell
cd TaskManager
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

#### Étape 5 : Mettre à jour le secret
Éditer `taskmanager/settings.py` :
```python
OIDC_RP_CLIENT_SECRET = 'votre-secret-copié'
```

#### Étape 6 : Initialiser la base
```powershell
python manage.py migrate
```

#### Étape 7 : Lancer l'application
```powershell
python manage.py runserver
```

### 11.3 Variables de configuration

| Variable | Description | Valeur par défaut |
|----------|-------------|-------------------|
| `KEYCLOAK_SERVER_URL` | URL du serveur Keycloak | `http://localhost:8080` |
| `KEYCLOAK_REALM` | Nom du realm | `taskmanager` |
| `OIDC_RP_CLIENT_ID` | ID du client OIDC | `django-taskmanager` |
| `OIDC_RP_CLIENT_SECRET` | Secret du client | À configurer |
| `LOGIN_REDIRECT_URL` | Redirection après login | `/tasks/` |
| `LOGOUT_REDIRECT_URL` | Redirection après logout | `/` |

---

## 12. Tests et validation

### 12.1 Plan de tests

#### 12.1.1 Tests d'authentification

| ID | Test | Résultat attendu | Statut |
|----|------|------------------|--------|
| T01 | Accès à /tasks/ sans session | Redirection vers Keycloak | ✅ |
| T02 | Login avec identifiants valides | Accès aux tâches | ✅ |
| T03 | Login avec identifiants invalides | Message d'erreur Keycloak | ✅ |
| T04 | Logout depuis Django | Déconnexion SSO complète | ✅ |
| T05 | Session SSO existante | Login automatique | ✅ |

#### 12.1.2 Tests fonctionnels

| ID | Test | Résultat attendu | Statut |
|----|------|------------------|--------|
| T06 | Affichage liste vide | Message "Aucune tâche" | ✅ |
| T07 | Ajout d'une tâche | Tâche créée et affichée | ✅ |
| T08 | Marquer tâche terminée | État modifié | ✅ |
| T09 | Suppression tâche | Tâche supprimée | ✅ |
| T10 | Isolation utilisateurs | Tâches propres à chaque user | ✅ |

#### 12.1.3 Tests de sécurité

| ID | Test | Résultat attendu | Statut |
|----|------|------------------|--------|
| T11 | Accès tâche autre utilisateur | Erreur 404 | ✅ |
| T12 | Manipulation URL task_id | Erreur 404 | ✅ |
| T13 | Token expiré | Re-authentification | ✅ |

### 12.2 Scénario de démonstration SSO

#### Démonstration principale : SSO entre 2 applications

1. **Ouvrir** http://localhost:8000 (Django TaskManager)
2. **Cliquer** sur "Se connecter avec Keycloak"
3. **Observer** la redirection vers Keycloak
4. **Se connecter** avec testuser/password123
5. **Observer** la redirection vers /tasks/
6. **Ajouter** plusieurs tâches avec catégories et priorités
7. **Utiliser** les filtres
8. **OUVRIR UN NOUVEL ONGLET** → http://localhost:3000 (Grafana)
9. **Cliquer** sur "Sign in with Keycloak"
10. **OBSERVER : Pas de demande de login !** (SSO en action)
11. **Accès automatique** à Grafana
12. **Se déconnecter** de Django
13. **Vérifier** la déconnexion sur Grafana aussi

---

## 13. Livrables

### 13.1 Liste des livrables

| # | Livrable | Format | Description |
|---|----------|--------|-------------|
| 1 | Code source Django | Python | Application TaskManager complète |
| 2 | docker-compose.yml | YAML | Configuration Keycloak |
| 3 | Cahier des charges | Markdown | Ce document |
| 4 | Documentation technique | Markdown | README.md, ARCHITECTURE.md |
| 5 | Captures d'écran | PNG | Configuration Keycloak |
| 6 | Schéma d'architecture | ASCII/PNG | Flux OIDC |
| 7 | Présentation | PDF/PPTX | Support de démonstration |

### 13.2 Arborescence des livrables

```
Keycloak/
├── 📄 docker-compose.yml           # Docker (Keycloak + Grafana)
├── 📄 CAHIER_DES_CHARGES.md        ← Ce document
├── 📄 README.md
├── 📄 ARCHITECTURE.md
├── 📄 GUIDE_SSO_COMPLET.md         # Guide SSO multi-apps
├── 📄 .gitignore
│
├── 📁 TaskManager/
│   ├── 📄 manage.py
│   ├── 📄 requirements.txt
│   ├── 📁 taskmanager/
│   ├── 📁 tasks/
│   ├── 📁 templates/
│   └── 📁 static/
│
├── 📁 screenshots/               (à créer)
│   ├── keycloak-realm.png
│   ├── keycloak-client-django.png
│   ├── keycloak-client-grafana.png
│   ├── keycloak-user.png
│   ├── app-home.png
│   ├── app-tasks.png
│   ├── grafana-dashboard.png
│   └── sso-demo.png
│
└── 📁 presentation/              (à créer)
    └── presentation.pdf
```

---

## 14. Glossaire

| Terme | Définition |
|-------|------------|
| **OIDC** | OpenID Connect - Protocole d'authentification basé sur OAuth 2.0 |
| **SSO** | Single Sign-On - Authentification unique pour plusieurs applications |
| **IdP** | Identity Provider - Fournisseur d'identité (Keycloak) |
| **RP** | Relying Party - Application cliente (Django) |
| **OP** | OpenID Provider - Serveur OIDC (Keycloak) |
| **Realm** | Espace isolé de gestion dans Keycloak |
| **Client** | Application enregistrée auprès de Keycloak |
| **JWT** | JSON Web Token - Format de token signé |
| **Access Token** | Token d'accès aux ressources protégées |
| **ID Token** | Token contenant les informations d'identité |
| **Refresh Token** | Token pour renouveler l'access token |
| **Claims** | Informations contenues dans un token JWT |
| **Authorization Code** | Code temporaire échangé contre des tokens |
| **Callback URL** | URL de retour après authentification |
| **CSRF** | Cross-Site Request Forgery - Type d'attaque web |
| **State** | Paramètre anti-CSRF dans le flux OIDC |

---

## Annexes

### A. Configuration complète settings.py (OIDC)

```python
# ============================================================================
# CONFIGURATION KEYCLOAK / OIDC
# ============================================================================

AUTHENTICATION_BACKENDS = [
    'mozilla_django_oidc.auth.OIDCAuthenticationBackend',
    'django.contrib.auth.backends.ModelBackend',
]

KEYCLOAK_SERVER_URL = 'http://localhost:8080'
KEYCLOAK_REALM = 'taskmanager'

OIDC_OP_AUTHORIZATION_ENDPOINT = f'{KEYCLOAK_SERVER_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/auth'
OIDC_OP_TOKEN_ENDPOINT = f'{KEYCLOAK_SERVER_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/token'
OIDC_OP_USER_ENDPOINT = f'{KEYCLOAK_SERVER_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/userinfo'
OIDC_OP_JWKS_ENDPOINT = f'{KEYCLOAK_SERVER_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/certs'
OIDC_OP_LOGOUT_ENDPOINT = f'{KEYCLOAK_SERVER_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/logout'

OIDC_RP_CLIENT_ID = 'django-taskmanager'
OIDC_RP_CLIENT_SECRET = 'votre-secret'
OIDC_RP_SIGN_ALGO = 'RS256'
OIDC_RP_SCOPES = 'openid email profile'

LOGIN_URL = '/oidc/authenticate/'
LOGIN_REDIRECT_URL = '/tasks/'
LOGOUT_REDIRECT_URL = '/'

OIDC_CREATE_USER = True
OIDC_STORE_ACCESS_TOKEN = True
OIDC_STORE_ID_TOKEN = True
OIDC_OP_LOGOUT_URL_METHOD = 'tasks.oidc.provider_logout'
ALLOW_LOGOUT_GET_METHOD = True
```

### B. Commandes utiles

```powershell
# Démarrer Keycloak
docker compose up -d

# Arrêter Keycloak
docker compose down

# Voir les logs Keycloak
docker logs keycloak

# Activer l'environnement Python
.\venv\Scripts\Activate.ps1

# Lancer Django
python manage.py runserver

# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superuser Django
python manage.py createsuperuser
```

---

**Fin du cahier des charges**

*Document rédigé dans le cadre du cours de Web Avancé - Master 2*
*Groupe 1 – Gestion centralisée des identités avec Keycloak*
*SSO entre une application Django et un portail Grafana*
