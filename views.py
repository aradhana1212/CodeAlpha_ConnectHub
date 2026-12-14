
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.db.models import Count
from .models import Post, Like, Comment, Follow, Profile


# HOME PAGE
@login_required
def home(request):
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        image_url = request.POST.get('image_url', '').strip()

        if content or image_url:
            Post.objects.create(
                user=request.user,
                content=content,
                image_url=image_url
            )

        return redirect('home')

    posts = Post.objects.annotate(
        total_likes=Count('like', distinct=True),
        total_comments=Count('comments', distinct=True)
    ).order_by('-created_at')

    suggested_users = User.objects.exclude(
        id=request.user.id
    ).order_by('username')[:3]

    following_ids = Follow.objects.filter(
        follower=request.user
    ).values_list('following_id', flat=True)

    return render(request, 'posts/index.html', {
        'posts': posts,
        'suggested_users': suggested_users,
        'following_ids': following_ids,
    })


# LIKE AND UNLIKE
@login_required
def like_post(request, post_id):
    if request.method == 'POST':
        post = Post.objects.get(id=post_id)

        like = Like.objects.filter(
            post=post,
            user=request.user
        )

        if like.exists():
            like.delete()
        else:
            Like.objects.create(
                post=post,
                user=request.user
            )

    return redirect('home')


# ADD COMMENT
@login_required
def add_comment(request, post_id):
    if request.method == 'POST':
        post = Post.objects.get(id=post_id)
        content = request.POST.get('content', '').strip()

        if content:
            Comment.objects.create(
                post=post,
                user=request.user,
                content=content
            )

    return redirect('home')


# FOLLOW AND UNFOLLOW
@login_required
def follow_user(request, user_id):
    if request.method == 'POST':
        following_user = User.objects.get(id=user_id)

        if request.user != following_user:
            follow = Follow.objects.filter(
                follower=request.user,
                following=following_user
            )

            if follow.exists():
                follow.delete()
            else:
                Follow.objects.create(
                    follower=request.user,
                    following=following_user
                )

    return redirect('home')


# REGISTER
def register(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            error = 'Please enter username and password.'

        elif User.objects.filter(username=username).exists():
            error = 'Username already exists.'

        else:
            User.objects.create_user(
                username=username,
                password=password
            )
            return redirect('login')

    return render(request, 'posts/register.html', {
        'error': error
    })


# LOGIN
def user_login(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error = 'Invalid username or password.'

    return render(request, 'posts/login.html', {
        'error': error
    })


# LOGOUT
def user_logout(request):
    logout(request)
    return redirect('login')


# PROFILE
@login_required
def user_profile(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        profile.bio = request.POST.get('bio', '')
        profile.profile_image = request.POST.get(
            'profile_image', ''
        )
        profile.save()

        return redirect('profile')

    return render(request, 'posts/profile.html', {
        'profile': profile
    })
