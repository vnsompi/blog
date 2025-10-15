"""
urls for mapping blogs
"""
from django.urls import path
from . import  views

urlpatterns = [

    path('blog_list',views.blogs_list,name='home'),
    path('update/<int:id>/',views.update_blog_post,name='update'),
    path('delete/<int:id>/',views.delete_blog_post,name='delete'),

]