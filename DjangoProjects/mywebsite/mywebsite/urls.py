"""
URL configuration for mywebsite project.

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
from django.urls import path
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    ##path('blogs/', include('blogs.urls')), // eg  http://127.0.0.1:8000/blogs/allposts/python-intro
    path('', include('blogs.urls')),  # with this we can make home page of app as home page of main website,
                                            # also we dont need to mention the app name in URL. eg http://127.0.0.1:8000/allposts/python-intro in place of http://127.0.0.1:8000/blogs/allposts/python-intro
]
