from django.shortcuts import render, redirect
from .models import Tweet, Comment
from.forms import TweetForm
from django.shortcuts import get_object_or_404, redirect 
from django.contrib.auth.decorators import login_required
from.forms import UserRegistrationForm
from django.contrib.auth import login
from .models import Notification
from django.contrib.auth.models import User 
from django.db.models import Q



# 
# Create your views here.

def index(request):
    return render (request, 'index.html')

def home(request):
    return render(request, "home.html")


# @login_required
def tweet_list(request):
    # Handle notifications safely
    if request.user.is_authenticated:
        unread_count = request.user.notifications.filter(is_read=False).count()
    else:
        unread_count = 0

    # Fetch tweets (you can add ordering, filtering, or pagination)
    tweets = Tweet.objects.all().order_by('-created_at')  # latest first

    context = {
        'tweets': tweets,
        'unread_notifications_count': unread_count,
    }

    return render(request, 'tweet_list.html', context)



@login_required
def create_tweet(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user 
            tweet.save()

            # 🔔 Notify all other users
            from django.contrib.auth.models import User
            for user in User.objects.exclude(id=request.user.id):
                Notification.objects.create(
                    sender=request.user,
                    receiver=user,
                    message=f"{request.user.username} posted a new tweet!"
                )

            return redirect('tweet_list')  
    else:
        form = TweetForm()   # show empty form for GET request

    return render(request, 'create_tweet.html', {'form': form})
    

@login_required
def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk = tweet_id, user = request.user)

    if request.method == 'POST' :
        form  = TweetForm(request.POST, request.FILES, instance= tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')

    else:
        form = TweetForm(instance= tweet)
        return render(request, 'create_tweet.html', {'form': form}) 

        
@login_required    
def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk = tweet_id, user = request.user)

    if request.method  == 'POST':
        tweet.delete()
        return redirect('tweet_list')
    return render(request, 'tweet_confirm_delete.html', {'tweet':tweet})



def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            user.email = form.cleaned_data['email']
            user.save()
            login(request, user)
            return redirect('tweet_list')
        return render(request, 'registration/register.html', {'form': form})
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def profile_view(request, username):
    user_profile = get_object_or_404(User, username=username)
    return render(request, "profile.html", {"profile_user": user_profile})



@login_required
def like_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    if request.user in tweet.likes.all():
        tweet.likes.remove(request.user)   # Unlike
    else:
        tweet.likes.add(request.user)

        if tweet.user != request.user:
            Notification.objects.create(
                sender=request.user,
                receiver=tweet.user,
                message=f"{request.user.username} liked your tweet!"
            ) 

    # return redirect('tweet_list') 
    next_url = request.META.get("HTTP_REFERER", "tweet_list")
    return redirect(next_url)   





@login_required
def add_comment(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            Comment.objects.create(tweet=tweet, user=request.user, text=text)

            if tweet.user != request.user:
                Notification.objects.create(
                    sender=request.user,
                    receiver=tweet.user,
                    message=f"{request.user.username} commented on your tweet!"
                )
                            
    # return redirect("tweet_list")
    next_url = request.META.get("HTTP_REFERER", "tweet_list")
    return redirect(next_url)


@login_required
def notifications_redirect(request):
    notifications = Notification.objects.filter(receiver=request.user).order_by('-created_at')
    return render(request, "notifications.html", {"notifications": notifications})


def notification_redirect(request, pk):
    notification = get_object_or_404(Notification, pk=pk, receiver=request.user)
    notification.is_read = True
    notification.save()
    # Redirect to somewhere relevant (e.g. tweet list or home)
    return redirect("tweet_list")



def explore(request):
    # Exclude tweets by the current user
    if request.user.is_authenticated:
        tweets = Tweet.objects.exclude(user=request.user).order_by('-created_at')
    else:
        tweets = Tweet.objects.all().order_by('-created_at')
    context = {
        'tweets': tweets
    }
    return render(request, 'explore.html', context)


def search_tweets(request):
    query = request.GET.get('q', '')  # get search query from ?q= in URL
    tweets = Tweet.objects.all()

    if query:
        tweets = tweets.filter(
            Q(text__icontains=query) | 
            Q(user__username__icontains=query) |
            Q(video_description__icontains=query)
        )

    return render(request, "search_results.html", {"tweets": tweets, "query": query})    


@login_required
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)
    profile_to_follow = user_to_follow.profile  # get the profile
    request.user.profile.following.add(profile_to_follow)
    return redirect("profile", username=username)

@login_required
def unfollow_user(request, username):
    user_to_unfollow = get_object_or_404(User, username=username)
    profile_to_unfollow = user_to_unfollow.profile  # get the profile
    request.user.profile.following.remove(profile_to_unfollow)
    return redirect("profile", username=username)
