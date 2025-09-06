from django.contrib import admin
from blog.models import Post, Author, Tags

class PostAdmin(admin.ModelAdmin):
    list_filter = ("author", "date", "caption")
    list_display = ("title", "date", "author")
    prepopulated_fields = {"slug": ("title",)}

admin.site.register(Post, PostAdmin)
admin.site.register(Author)
admin.site.register(Tags)

# Register your models here.
