from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required



from .models import Post
from .forms import PostForm
from .forms import CommentForm
from .forms import ProfileForm




def post_list(request):
    posts = Post.objects.all()  # fetch all posts from the database
    return render(request, 'blogapp/post_list.html', {'posts': posts})


from django.shortcuts import render, get_object_or_404, redirect
from .models import Post, Comment
from .forms import CommentForm

def post_detail(request, pk):
    # Get the post by its ID (pk = primary key)
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all()  # fetch all comments related to this post

    if request.method == "POST":
        # If the request is POST, it means someone submitted the comment form
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)  # don’t save yet
            comment.post = post               # attach the comment to the post
            comment.user = request.user       # attach the comment to the logged-in user
            comment.save()                    # now save it
            return redirect('post-detail', pk=post.pk)  # refresh the page
    else:
        # If it’s just a GET request, show an empty comment form
        form = CommentForm()

    return render(request, 'blogapp/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })
   




def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user   # 🔑 attach logged-in user
            post.save()
    else:
        form = PostForm()
    return render(request, 'blogapp/post_edit.html', {'form': form})


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # log the user in after signup
            return redirect('post-list')  # redirect to blog homepage
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


@login_required
def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    return render(request, 'blogapp/profile.html', {'profile_user': user})
    
@login_required
def edit_profile(request):
    profile = request.user.profile  # gets the logged-in user's profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'blogapp/edit_profile.html', {'form': form})



    