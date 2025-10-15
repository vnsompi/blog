"""
model for our blog
"""
from django.db import models
from django.utils.text import slugify


class BlogPost(models.Model):
    """the blog post model"""
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    content  = models.TextField()
    thumbnail = models.ImageField(upload_to="images/", blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        """take the title and create a slug from it"""
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


    def __str__(self):
        return self.title
