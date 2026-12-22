from django.contrib import admin
from .models import Service, Project, ProjectGallery, Inquiry, JournalPost


class ProjectGalleryInline(admin.TabularInline):
    """
    Allows adding images/videos directly inside the Project edit page.
    """
    model = ProjectGallery
    extra = 1  # Shows one empty row by default
    fields = ('image', 'video', 'caption', 'order')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'service', 'year', 'layout_type', 'is_featured')
    list_filter = ('service', 'is_featured', 'layout_type')
    search_fields = ('title', 'client')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectGalleryInline]

    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'client', 'slug', 'service', 'year', 'is_featured')
        }),
        ('Layout & Visuals', {
            'fields': ('layout_type', 'hero_image', 'hero_video', 'accent_color')
        }),
        ('Content', {
            'fields': ('summary', 'challenge', 'solution', 'result', 'live_link')
        }),
        ('Technical Specs', {
            'fields': ('specs',),
            'classes': ('collapse',),
            'description': 'JSON Format: {"Role": "Design", "Stack": "Django"}'
        }),
    )


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'creative_tag', 'order')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('order',)


@admin.register(JournalPost)
class JournalPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_at', 'is_published')
    list_filter = ('category', 'is_published', 'published_at')
    search_fields = ('title', 'excerpt', 'body')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'

    fieldsets = (
        ('Article', {
            'fields': ('title', 'slug', 'category', 'excerpt', 'published_at', 'is_published')
        }),
        ('Media', {
            'fields': ('cover_image', 'cover_video', 'accent_color')
        }),
        ('Author', {
            'fields': ('author_name', 'author_role', 'author_image')
        }),
        ('Content', {
            'fields': ('body',),
        }),
    )


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'service_interest', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at', 'service_interest')
    readonly_fields = ('created_at',)
    search_fields = ('name', 'email', 'message')