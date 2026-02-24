from django.contrib import admin
from .models import Book, Category, Review


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "owner",
        "category",
        "published_date",
        "created_at",
    )
    search_fields = ("title", "author")
    list_filter = ("category", "published_date")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("book", "user", "rating", "created_at")
    search_fields = ("book__title", "user__username")
