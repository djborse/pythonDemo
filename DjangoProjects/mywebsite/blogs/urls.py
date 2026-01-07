from django.urls import path
from . import views
urlpatterns = [
    path('', views.home_page),
path('allposts', views.allblogposts),
#    path('allposts/python-intro', views.python_intro),
#path('allposts/django-basics', views.django_basics),
#path('allposts/python-oops', views.python_ooops),
#    path('allposts/<int:blog>', views.blog_post_by_number),
#    path('allposts/<str:blog>', views.blog_post)
    path('allposts/<slug:blog>', views.blog_post, name="allposts")  # Sluf rejects the invalid URLs
]

