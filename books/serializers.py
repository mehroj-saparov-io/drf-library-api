from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Book, Review


class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Review
        fields = ["id", "user", "text", "rating", "created_at"]


class BookSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    category = serializers.StringRelatedField()  # Category nomini chiqaradi
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "description",
            "published_date",
            "owner",
            "category",
            "reviews",
        ]


class UserSerializer(serializers.ModelSerializer):
    books = BookSerializer(many=True, read_only=True)  # primary key emas, full info

    class Meta:
        model = User
        fields = ["id", "username", "books"]
