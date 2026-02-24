from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Book, Review
from .serializers import BookSerializer, ReviewSerializer


# Foydalanuvchi faqat o'z kitobini tahrirlashi uchun permission
class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Read-only ruxsat
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write faqat owner
        return obj.owner == request.user


# Book CRUD + search + ordering + nested reviews
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    # Search va ordering qo‘shildi
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        "title",
        "author",
        "category__name",
    ]  # title, author, category bo'yicha qidiruv
    ordering_fields = ["published_date", "created_at"]  # tartiblash mumkin

    # Kitob yaratishda owner avtomatik save qilinadi
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    # Optional: Bookni favorite ga qo‘shish
    @action(
        detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated]
    )
    def favorite(self, request, pk=None):
        book = self.get_object()
        book.favorited_by.add(request.user)
        return Response({"status": "book added to favorites"})

    # Optional: Book reviews ni ko‘rsatish
    @action(detail=True, methods=["get"])
    def reviews(self, request, pk=None):
        book = self.get_object()
        serializer = ReviewSerializer(book.reviews.all(), many=True)
        return Response(serializer.data)
