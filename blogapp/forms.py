from django import forms
from .models import Post
from .models import Comment
from .models import Profile


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']  # fields users can fill

       


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment #Use the Comment model.
        fields = ['content'] #Only include the content field in the form
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Write a comment...'})
        }


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio' , 'profile_pic']