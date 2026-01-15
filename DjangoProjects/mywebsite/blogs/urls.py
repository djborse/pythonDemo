from django.urls import path
from . import views
urlpatterns = [
#    path('allposts/python-intro', views.python_intro),
#path('allposts/django-basics', views.django_basics),
#path('allposts/python-oops', views.python_ooops),
#    path('allposts/<int:blog>', views.blog_post_by_number),
#    path('allposts/<str:blog>', views.blog_post)
    path('', views.home_page, name="home"),
    path('allposts', views.allblogposts, name="all-posts"),
    path('allposts/<slug:blog>/', views.blog_post, name="blog-post")  # slug rejects the invalid URLs
]

