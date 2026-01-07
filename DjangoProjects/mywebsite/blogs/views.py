from logging import exception

from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.urls import reverse
from fontTools.misc.cython import returns


# Create your views here.

def home_page(request):
    return HttpResponse("Home page for our blogs")

def blogposts(request):
    return HttpResponse("Hello, world.")

def python_intro(request):
    return HttpResponse("python post")

def django_basics(request):
    return HttpResponse("Django basic blog post")

def python_ooops(request):
    return HttpResponse("Object Oriented Programming with Python")


blog_list = {
        "python-intro": "</b>Python Introduction Blog<b>",
        "python-oops": "</b>Python Oriented Programming<b>",
        "django-basics": "</b>Django Basics<b>",
    }

def allblogposts(response):
    list_items="";
    blog_url_list=list(blog_list.keys());
    for blog_url in blog_url_list:
        blog_path = reverse("allposts",args=[blog_url])
        list_items += f'<li><a href="{blog_path}">{blog_url.capitalize()}</a></li>'

    res_data =f'<ul>{list_items}</ul>'
    return HttpResponse(res_data)

def blog_post(request, blog):
    '''        if blog == "python-intro":
            res = HttpResponse("Python Introduction")
        elif blog == "django-basics":
            res = HttpResponse("Django Basics")
        elif blog == "python-oops":
            res = HttpResponse("Python OOPS")
        else:
            return HttpResponseNotFound("Blog post not found")
            '''
    try:
        res = blog_list[blog]
    except Exception:
        return HttpResponseNotFound("Blog post not found")
    else:
        return HttpResponse(res)


def blog_post_by_number(request, blog):
    return HttpResponse("Blog post number %s" % blog)