from django.urls import path
from . import views

app_name = 'threads'

urlpatterns = [
    path('create/', views.create_thread, name='create_thread'),
    path('my-threads/', views.my_threads, name='my_threads'),
]