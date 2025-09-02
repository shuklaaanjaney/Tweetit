from django import forms
from .models import Tweet, Comment
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['text', 'photo', 'video', 'video_thumbnail', 'video_description']
        # No widget tweaks; styling will be applied via template CSS
        widgets = {
            'text': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'What’s happening?'
            }),
            'video_description': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Add a description for your video...'
            }),
        }


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        # Only minimal attributes for placeholder
        widgets = {
            'text': forms.TextInput(attrs={
                'placeholder': 'Write a comment...'
            })
        }


