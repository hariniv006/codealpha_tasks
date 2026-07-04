**Mini Social Media Platform**

A fully-featured social media web application built with Django, featuring user authentication, posts, comments, likes, follow system, and real-time notifications.

 Features
# User Authentication
✅ User registration with email validation

✅ Login/Logout functionality

✅ Profile management with profile picture upload

✅ Password validation and security

# Posts & Content
✅ Create text posts

✅ Upload images with posts

✅ Edit own posts

✅ Delete own posts

✅ View personalized feed

✅ Post detail page with comments

# Social Interactions
✅ Like/Unlike posts (AJAX-powered)

✅ Add comments to posts

✅ Follow/Unfollow users

✅ View followers/following lists

✅ Personalized feed from followed users

# Notifications
✅ Real-time notifications for:

New followers

Unfollows

Likes on your posts

Comments on your posts

✅ Unread notification count

✅ Mark notifications as read

# Search & Discovery
✅ Search users by username

✅ Search posts by content

✅ Explore new users

 # Quick Start
**Prerequisites**
Python 3.8 or higher
pip (Python package manager)

 # Project Structure
 social_media_site/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── social_media/          # Project configuration
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                  # Main application
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── context_processors.py
│   ├── management/
│   │   └── commands/
│   │       └── create_profiles.py
│   ├── templatetags/
│   │   ├── __init__.py
│   │   └── custom_filters.py
│   └── templates/
│       └── core/
│           ├── base.html
│           ├── feed.html
│           ├── profile.html
│           ├── profile_detail.html
│           ├── follow_list.html
│           ├── post_create.html
│           ├── post_edit.html
│           ├── post_detail.html
│           ├── login.html
│           ├── register.html
│           ├── search.html
│           └── notifications.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── media/
    └── profile_pics/
        └── default.jpg

**Tech Stack**
# Backend:

Django 4.2+

SQLite (default, can be switched to PostgreSQL/MySQL)

Django Crispy Forms with Bootstrap 5

# Frontend:

HTML5

CSS3 with Bootstrap 5

JavaScript with jQuery

Font Awesome Icons

# Dependencies
Django>=4.2
Pillow>=9.0
django-crispy-forms>=2.0
crispy-bootstrap5>=0.7



# Features Showcase
**User Profile**
View profile with bio and profile picture

Edit profile information

See post count, followers, following

Follow/Unfollow users

**Feed**
Personalized feed from followed users

Create new posts with images

Like posts with AJAX

Add comments

View post details

**Notifications**
Bell icon shows unread count

Receive notifications for likes, comments, follows

Mark all as read

Click notification to view details

**Search**
Search users by username

Search posts by content

Filter results in real-time

**Installation**
1. #  Clone the repository

git clone <repository-url>
cd social_media_site

2. # Create and activate virtual environment

Windows (PowerShell):

python -m venv venv
venv\Scripts\Activate.ps1

3. # Install dependencies

pip install -r requirements.txt

4. # Set up database

python manage.py makemigrations
python manage.py migrate

5. # Create superuser (admin)

python manage.py createsuperuser

4. # Create profiles for existing users (if any)

python manage.py create_profiles

5. # Run the development server

python manage.py runserver

# Access the application

Main app: http://127.0.0.1:8000/

Admin panel: http://127.0.0.1:8000/admin/

Developer
HARINI.V-https://github.com/hariniv006