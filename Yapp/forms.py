from django import forms
from .models import Post, Comment
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

# form banaune for posts
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'image']  
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 3, 
                'placeholder': "Create post...", 
                'class': 'post-textarea'
            })

        }
# form banaune for comments
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text'] 
        widgets = {
            'text': forms.Textarea(attrs={
                'rows': 1, 
                'placeholder': 'Write a comment...', 
                'class': 'comment-textarea'
            })
        }

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')
    

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        
        for field in self.fields.values():
             field.help_text = ""

        
        


