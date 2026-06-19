"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from authuser import views
from rest_framework.routers import DefaultRouter

route=DefaultRouter()
route.register('tasks',views.tasks)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', view=views.register_user),
    path('list/',view=views.listUsers),
    path('login/', view=views.Login.as_view(), name='login'), # <-- Add this line
    path('profile/',view=views.Profile.as_view()),
    path('task/add/',view=views.add_task.as_view()),
    path('logout/',view=views.logout.as_view()),
    path('',include(route.urls))

]
