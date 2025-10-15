"""
view for blogs
"""
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import BlogPost
from .serializers import BlogPostSerializer


@api_view(['GET', 'POST'])
def blogs_list(request):
    """Get a list of post or  create a new post"""

    if request.method == 'GET':
        posts = BlogPost.objects.all()
        serializer = BlogPostSerializer(posts, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = BlogPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT'])
def update_blog_post(request,id):
    """Get and Update Blog Post by id """

    try:
        post = BlogPost.objects.get(id=id)
    except BlogPost.DoesNotExist:
        return Response({'message':'BlogPost not found'}, status=status.HTTP_404_NOT_FOUND)


    serializer = BlogPostSerializer(post, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['DELETE'])
def delete_blog_post(request,id):
    """Delete a BlogPost by id """
    try:
        post = BlogPost.objects.get(id=id)
    except BlogPost.DoesNotExist:
        return Response({'message':'BlogPost with this id is not match'},
                        status=status.HTTP_404_NOT_FOUND)
    post.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)





