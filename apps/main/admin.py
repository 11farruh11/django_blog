from django.contrib import admin

from .models import Category, FAQ, Article, Comment, ArticleImage


class ArticleImageInline(admin.StackedInline):
    model = ArticleImage
    extra = 1


class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    list_display_links = ['id', 'name']
    search_fields = ['name']


class ArticleAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'views', 'is_visible', 'category', 'author']
    list_display_links = ['id', 'title']
    list_editable = ['category', 'is_visible', 'author']
    readonly_fields = ['views']
    list_filter = ['category', 'author', 'is_visible', 'created_at']
    search_fields = ['title']
    inlines = [
        ArticleImageInline
    ]
    list_per_page = 30


admin.site.register(Category, CategoryAdmin)
admin.site.register(FAQ)
admin.site.register(Article, ArticleAdmin)
admin.site.register(Comment)
