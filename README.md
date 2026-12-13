# Forum

Site de forum développé avec Django. Les utilisateurs peuvent créer un compte, publier des sujets, participer aux discussions et personnaliser leur profil. L’interface propose également un thème clair ou sombre et des traductions en français et en anglais.

## Fonctionnalités

- Inscription, connexion et gestion du profil
- Création de publications classées par topic et ajout de commentaires
- Personnalisation du profil et choix du thème
- Pages d’actualités, de contact, de plan du site, de mentions légales et d’informations RGPD
- Interface d’administration Django

## Technologies

- Python 3.12 ou version ultérieure
- Django 6.1
- SQLite
- HTML, CSS et JavaScript

## Installation

1. Cloner le dépôt et se placer dans le dossier du projet.
2. Créer puis activer un environnement virtuel :

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Sous Windows, activer l’environnement avec `.venv\Scripts\activate`.

3. Installer Django :

   ```bash
   python -m pip install "Django>=6.1,<6.2"
   ```

4. Appliquer les migrations :

   ```bash
   python manage.py migrate
   ```

5. (Facultatif) Créer un compte administrateur :

   ```bash
   python manage.py createsuperuser
   ```

## Lancer le serveur

```bash
python manage.py runserver
```

Le site est disponible à l’adresse <http://127.0.0.1:8000/>. L’administration Django se trouve sur <http://127.0.0.1:8000/admin/>.

## Pages et routes

Les routes ci-dessous sont définies dans `posts/urls.py`. Les paramètres entre chevrons sont dynamiques : `<uuid:...>` attend un identifiant UUID et `<str:...>` une chaîne de caractères.

| Page ou action | Pattern URL | Détails |
| --- | --- | --- |
| Accueil / discussions | `/` | Liste des topics et publications |
| Contact | `/contact/` | Page de contact |
| Création de compte | `/creation/` | Affiche le formulaire d’inscription |
| Inscription | `/inscription/` | Traite le formulaire d’inscription (`GET` et `POST`) |
| Connexion | `/login/` | Connexion au compte |
| Déconnexion | `/logout/` | Déconnecte l’utilisateur |
| Profil | `/profil/<str:pseudo>/` | Affiche le profil correspondant au pseudo |
| Modification du profil | `/modification/` | Modifie ou supprime le compte connecté |
| Personnalisation du profil | `/decoration/<uuid:user_id>/` | Page de personnalisation liée à l’identifiant utilisateur |
| Création d’une publication | `/post_create/` | Formulaire réservé aux utilisateurs connectés |
| Détail d’une publication | `/post/<uuid:post_id>/` | Affiche une publication et ses commentaires |
| Actualités | `/actualite/` | Journal des nouveautés du site |
| Plan du site | `/plan-du-site/` | Liste des pages du site |
| Informations RGPD | `/rgpd/` | Informations relatives aux données personnelles |
| Mentions légales | `/mentions_legales/` | Mentions légales |
| Administration | `/admin/` | Interface d’administration Django |

Les publications et commentaires nécessitent un compte connecté. La route `/creation/` affiche le formulaire, qui envoie ses données à `/inscription/`.

## Structure du projet

```text
forum/                 Configuration Django et routes principales
posts/                 Modèles, vues, routes et templates de l’application
posts/templates/posts/ Pages HTML
static/                Feuilles de style, scripts, images et traductions
manage.py              Commandes d’administration Django
```

## Tests

```bash
python manage.py test
```
