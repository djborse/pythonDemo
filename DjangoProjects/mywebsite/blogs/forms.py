from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        #fields = "__all__"
        #fields = ["user_name", "user_email","comment"]
        exclude = ['post']
        labels = {"user_name": "User Name", "user_email":"Email:","comment":"Your comment"}