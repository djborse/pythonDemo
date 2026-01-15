from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect, Http404
from django.urls import reverse


from datetime import  date
from .forms import CommentForm

from .models import Post

'''blog_details = [
    {
        "slug": "python-intro",
        "image": "Python.jpg",
        "date": date(2025, 10, 15),
        "title": "Python Introduction",
        "preview": """ Python is a open source programming langauge that is used widely Application 
                """,
        "content": """
         Python is a high-level programming language known for its simple and readable syntax. It was created in 1991 by Guido van Rossum to make programming easy to learn and use.

It allows writing programs with fewer lines of code, improving readability.
It automatically detects variable types at runtime, eliminating the need for explicit declarations.
It is used in web development, data analysis, automation, and many other fields.
It supports object-oriented, functional, and procedural programming styles.
         """
    },
    {
        "slug": "python-oops",
        "image": "Python-OOPS.jpg",
        "date": date(2025, 12, 25),
        "title": "Python Object Orientation Langauge Basics",
        "preview": """ Python is Object oriented langauge thats supports the creating object which encapsulates  the attributes and methods 
                """,
        "content": """
Python Object-Oriented Programming (OOP) is a powerful paradigm that helps developers write modular, reusable, and scalable code. In Python, which is object-oriented at its core, everything is an object. Understanding OOP fundamentals is key to building cleaner and more efficient applications. 
This blog post will walk you through the core concepts, often referred to as the four pillars of OOP: Encapsulation, Inheritance, Polymorphism, and Abstraction. 
         """
    },
    {
        "slug": "django-basics",
        "image": "Django.png",
        "date": date(2026, 1, 10),
        "title": "Getting Started with Django: The Python Web Framework for Perfectionists",
        "preview": """
        Explore the essentials of Django, the high-level Python web framework that encourages rapid development and clean, pragmatic design. 
        This post covers its core philosophy, key components, and the steps to build your first application.  
                """,
        "content": """
        Django is a powerful, open-source web framework that simplifies the creation of complex, database-driven websites. Built by experienced developers, it handles much of the hassle of web development, so you can focus on writing your app without needing to reinvent the wheel.
Why Choose Django?
Django follows the "Don't Repeat Yourself" (DRY) principle and provides numerous built-in features, allowing for fast and secure development.
Fast Development: Django helps you build applications quickly.
Security: Built-in protections against common threats like SQL injection and Cross-Site Request Forgery (CSRF).
Scalability: Designed to handle high-traffic applications.
Batteries-included: Comes with an admin interface, authentication, and an Object-Relational Mapper (ORM) out of the box.
         """
    },
    {
        "slug": "tkinter",
        "image": "tkinter.jpg",
        "date": date(2026, 1, 5),
        "title": "Tkinter Basics: Building Your First Python GUI Application",
        "preview": """ Tkinter is Python's standard library for creating Graphical User Interfaces (GUIs). 
        It's beginner-friendly and comes built-in with most Python installations. 
        This guide covers the fundamental concepts you need to start building simple desktop applications, 
        from creating your main window to adding interactive elements like buttons and labels. 
                """,
        "content": """
        Introduction to Tkinter
What is Tkinter? Tkinter is the standard Python interface to the Tcl/Tk GUI toolkit. It provides a simple and intuitive way to build cross-platform desktop applications (Windows, macOS, Linux) without requiring external installations.
Why use it? It is part of the standard Python library, making it readily available and widely used in introductory GUI programming. It’s an excellent choice for learning GUI fundamentals and quickly prototyping applications.
Core Concepts
Widgets: These are the building blocks of any Tkinter application, such as buttons, labels, text boxes, and menus. Each widget is an object that you add to your application window.
Main Window (Root): Every Tkinter application starts with a main or "root" window, created using the Tk() class. This acts as the primary container for all other widgets.
Geometry Managers: These managers (pack(), grid(), place()) are used to organize and position widgets within a window or frame. They define the layout of your application.
         """
    },
    {
        "slug": "Regex",
        "image": "regex.jpg",
        "date": date(2025, 12, 5),
        "title": "Mastering the Text Maze: A Beginner's Guide to Regex Basics",
        "preview": """
        Learn the fundamentals of Regular Expressions (Regex), 
        a powerful tool used across programming and data analysis to search, validate, and manipulate text patterns efficiently. 
        This guide covers essential syntax and practical applications.
        """,
        "content": """
        What is Regex?
Regular Expressions (or Regex, for short) are a sequence of characters that define a powerful search pattern. Think of them as advanced wildcards. While a simple "find and replace" might locate every instance of a specific word, regex can find patterns like all valid email addresses, phone numbers, or dates formatted in a specific way, even if the exact characters vary.
Regex is supported in almost every programming language (Python, JavaScript, Java, etc.) and various tools, including text editors, Google Analytics, and databases, making it an essential skill for developers and data professionals alike.
Common Use Cases
Validating user input: Ensuring a phone number or email address is in the correct format before submission.
Data Cleaning and Extraction: Parsing large text files or logs to extract specific information, such as IP addresses or error codes.
Search and Replace: Performing complex search-and-replace operations in code or documents.
       """
    }

]'''

# Create your views here.

def home_page(request):
    #sorted_blogs = sorted(blog_details, key=lambda blog: blog["date"], reverse=True)
    #l_blogs = sorted_blogs[:2]

    # Read data from database
    l_blogs = Post.objects.all().order_by("-date")[:2]
    return render(request, "blogs/index.html",{"l_blogs": l_blogs})
    #res_data = render_to_string("blogs\index.html")
    #return HttpResponse(res_data)
    #return HttpResponse("Home page for our blogs")

def blogposts(request):
    return HttpResponse("Hello, world.")

def python_intro(request):
    return HttpResponse("python post")

def django_basics(request):
    return HttpResponse("Django basic blog post")

def python_ooops(request):
    return HttpResponse("Object Oriented Programming with Python")



def allblogposts(request):
    list_items=""
    ### blog_url_list=list(blog_details.keys())
    ## pass the List of dict , one dict for each blog
    blog_details = Post.objects.all().order_by("-date")
    return render(request, "blogs/allpostslist.html",{"blogs":blog_details })

    # option 2 : pass blog list to template and process it in template
    ###return render(request, "blogs/allpostslist.html",{"blogs":blog_url_list})
    ## Option 1 ; create list of blogs here and then set HTML
    for blog_url in blog_url_list:
        blog_path = reverse("allposts",args=[blog_url])
        list_items += f'<li><a href="{blog_path}">{blog_url.capitalize()}</a></li>'

    res_data =f'<ul>{list_items}</ul>'
    return HttpResponse(res_data)

def process_blog_name(blog):
    blog_list = blog.split("-")
    return " ".join(blog_list).title()

def get_blog_by_slug(blog_url):
    blog_details = Post.objects.all().order_by("-date")
    for blog in blog_details:
        if blog["slug"] == blog_url:
            return  blog
    return  None

def blog_post_by_number(request, blog):
    return HttpResponse("Blog post number %s" % blog)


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

    onepost = Post.objects.get(slug=blog)
    post_tags = onepost.tags.all()
    comments = onepost.comments.all().order_by("-id")
    if request.method == "POST":
        commented_data = request.POST
        form = CommentForm(commented_data)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = onepost
            comment.save()
            return HttpResponseRedirect(reverse("blog-post",args=[blog]))
        return render(request, "blogs/posts.html",{"post":onepost,"post_tags":post_tags, "comment_form":form,"all_comments":comments})
    else:
        #res = blog_details[blog]
        # option 1 : To modify the Blog Title as Title case
        #return render(request, "blogs\posts.html",{"blog_text":res, "blog_heading":process_blog_name(blog)})

        #Option 2 , use template filters to do it.
        #onepost = get_blog_by_slug(blog)

        form_data = CommentForm()
        if onepost is None:
            return HttpResponseNotFound("Blog post not found")

        print("onepost: ", onepost)

        return render(request, "blogs/posts.html",{"post":onepost,"post_tags":post_tags, "comment_form":form_data,"all_comments":comments})
