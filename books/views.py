from rest_framework import viewsets, permissions
from .models import Book
from .serializers import BookSerializer


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Read-only ruxsat
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write faqat owner
        return obj.owner == request.user


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
