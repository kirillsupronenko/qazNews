from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Post, Category, Advertisement


def index(request):
    latest_posts = Post.objects.order_by('-created_at')[:4]
    random_posts = Post.objects.order_by('?')[:6]
    ads = Advertisement.objects.order_by('?')[:4]
    categories = Category.objects.all()

    return render(request, 'index.html', {
        'latest_posts': latest_posts,
        'random_posts': random_posts,
        'ads': ads,
        'categories': categories
    })


def all_news(request):
    posts = Post.objects.all()
    ads = Advertisement.objects.order_by('?')[:4]
    categories = Category.objects.all()

    return render(request, 'all-news.html', {
        'posts': posts,
        'ads': ads,
        'categories': categories
    })


def read_news(request, pk):
    post = get_object_or_404(Post, pk=pk)

    related_posts = Post.objects.filter(
        category=post.category
    ).exclude(id=post.id).order_by('?')[:4]

    ads = Advertisement.objects.order_by('?')[:4]
    categories = Category.objects.all()

    return render(request, 'read-news.html', {
        'post': post,
        'related_posts': related_posts,
        'ads': ads,
        'categories': categories
    })


def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category)
    ads = Advertisement.objects.order_by('?')[:4]
    categories = Category.objects.all()

    return render(request, 'news-by-category.html', {
        'category': category,
        'posts': posts,
        'ads': ads,
        'categories': categories
    })


def search_page(request):
    categories = Category.objects.all()
    return render(request, 'search.html', {
        'categories': categories
    })


def search_results(request):
    query = request.GET.get('q')

    posts = Post.objects.filter(
        Q(title__icontains=query) |
        Q(content__icontains=query)
    )

    ads = Advertisement.objects.order_by('?')[:4]
    categories = Category.objects.all()

    return render(request, 'search-results.html', {
        'posts': posts,
        'query': query,
        'ads': ads,
        'categories': categories
    })