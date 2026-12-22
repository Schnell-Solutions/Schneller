from .models import Project, Service


def navigation(request):
    featured = list(
        Project.objects.filter(is_featured=True).order_by('-year', '-created_at')[:2]
    )
    if len(featured) < 2:
        extra = (
            Project.objects.exclude(id__in=[project.id for project in featured])
            .order_by('-created_at')[: 2 - len(featured)]
        )
        featured.extend(list(extra))

    return {
        'nav_services': Service.objects.all(),
        'nav_featured_projects': featured,
    }
