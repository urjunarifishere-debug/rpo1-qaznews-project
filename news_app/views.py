from django.shortcuts import render, get_object_or_404
from .models import Category, Post, Adv
from django.db.models import Q


def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')[:4]
    last_posts = Post.objects.all().order_by('-created_at')[:4]
    advs = Adv.objects.all()[:4]

    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs,
        'last_posts': last_posts
    }
    return render(request, "index.html", context)


def all_news_page(request):
    posts = Post.objects.all().order_by('-created_at')
    advs = Adv.objects.all()[:4]

    context = {
        'posts': posts,
        'advs': advs
    }
    return render(request, "all-news.html", context)


def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    advs = Adv.objects.all()[:4]

    context = {
        'category': category,
        'posts': posts,
        'advs': advs
    }
    return render(request, "news-by-category.html", context)


def search_page(request):
    advs = Adv.objects.all()[:4]
    context = {
        'advs': advs
    }
    return render(request, "search.html", context)


def search_results(request):
    query = request.GET.get('q')
    results = []
    advs = Adv.objects.all()[:4]

    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )

    context = {
        'query': query,
        'results': results,
        'advs': advs
    }
    return render(request, "search-results.html", context)


def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)
    related_posts = Post.objects.filter(
        category=post.category
    ).exclude(pk=pk).order_by('-created_at')[:4]
    advs = Adv.objects.all()[:4]

    context = {
        'post': post,
        'related_posts': related_posts,
        'advs': advs
    }
    return render(request, "read-news.html", context)