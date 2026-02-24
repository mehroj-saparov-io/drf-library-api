from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "owner", "published_date", "created_at")
    list_filter = ("author", "published_date")  # filter qo'shish
    search_fields = ("title", "author")  # qidiruv imkoniyati
    ordering = ("-created_at",)  # oxirgi qo‘shilgan kitoblar yuqorida
