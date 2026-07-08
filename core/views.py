from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DeleteView, UpdateView, DetailView
from .models import Post
# Create your views here.

class Home(ListView):
    model = Post
    template_name = 'index.html'
    context_object_name = 'posts'


class PostCreateView(CreateView):
    model = Post
    fields = ['title', 'content', 'muallif']
    success_url = reverse_lazy('home')
    template_name = 'create_post.html'

class PostDetailView(DetailView):
    model = Post
    template_name = 'post_detail.html'

class PostUpdateView(UpdateView):
    model = Post
    fields = ['title', 'content', 'muallif']
    success_url = reverse_lazy('home')
    template_name = 'create_post.html'

class PostDeleteView(DeleteView):
    model = Post
    success_url = reverse_lazy('home')
    template_name = 'confirm_delete.html'

        