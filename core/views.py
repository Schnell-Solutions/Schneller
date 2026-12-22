from django.shortcuts import render, get_object_or_404, redirect
from .models import Service, Project, JournalPost
from django.utils.text import slugify
from django.contrib import messages
from .forms import InquiryForm


def home(request):
    services = Service.objects.all()
    featured = Project.objects.filter(is_featured=True).order_by('-year', '-created_at')
    rest = Project.objects.filter(is_featured=False).order_by('-year', '-created_at')
    projects = list(featured) + list(rest)

    context = {
        'services': services,
        'projects': projects,
        'selected_work': projects[:6],
    }
    return render(request, 'index.html', context)


def project_archive(request):
    featured = Project.objects.filter(is_featured=True).select_related('service').order_by('-year', '-created_at')
    rest = Project.objects.filter(is_featured=False).select_related('service').order_by('-year', '-created_at')
    projects = list(featured) + list(rest)
    filter_services = Service.objects.filter(projects__isnull=False).distinct()
    return render(request, 'projects.html', {
        'projects': projects,
        'filter_services': filter_services,
    })


def project_detail(request, slug):
    # Prefetch 'gallery' (was gallery_images) to optimize loading mixed media
    project = get_object_or_404(Project.objects.select_related('service').prefetch_related('gallery'), slug=slug)
    related = list(
        Project.objects.select_related('service')
        .exclude(pk=project.pk)
        .filter(service=project.service)
        .order_by('-is_featured', '-year', '-created_at')[:3]
    )
    if len(related) < 3:
        related_ids = [item.pk for item in related] + [project.pk]
        related.extend(
            Project.objects.select_related('service')
            .exclude(pk__in=related_ids)
            .order_by('-is_featured', '-year', '-created_at')[: 3 - len(related)]
        )
    return render(request, 'project_detail.html', {
        'project': project,
        'related_projects': related,
    })


def services(request):
    services = Service.objects.prefetch_related('projects')
    projects = Project.objects.select_related('service').order_by('-is_featured', '-year', '-created_at')
    return render(request, 'services.html', {
        'services': services,
        'projects': projects,
    })


def service_detail(request, slug):
    service = get_object_or_404(Service.objects.prefetch_related('projects'), slug=slug)
    projects = list(Project.objects.select_related('service').order_by('-is_featured', '-year', '-created_at'))
    related_projects = list(service.projects.all())
    hero_project = related_projects[0] if related_projects else None

    faqs = [
        {
            'question': f'What does {service.name} include?',
            'answer': service.full_description + ' The work can include ' + ', '.join(service.features_list) + '.',
        },
        {
            'question': 'Can this service be combined with your other services?',
            'answer': 'Yes. schnell.solutions brings software engineering, AI automation, IT infrastructure, creative production, printing, and online business development together, so related work can be handled by one team.',
        },
        {
            'question': 'Who is this service for?',
            'answer': 'We work with businesses and organisations that want accessible, reliable, and innovative digital, technical, and creative solutions that simplify operations, strengthen their brand presence, and create opportunities for growth.',
        },
        {
            'question': 'How do we get started?',
            'answer': 'Tell us about your organisation and what you want to achieve. We can review the request, discuss the right scope, and recommend a practical next step.',
        },
    ]

    return render(request, 'service_detail.html', {
        'service': service,
        'services': Service.objects.exclude(pk=service.pk),
        'projects': projects,
        'related_projects': related_projects,
        'hero_project': hero_project,
        'featured_project': hero_project,
        'faqs': faqs,
    })


def about(request):
    services = Service.objects.all()
    projects = Project.objects.select_related('service').order_by('-is_featured', '-year', '-created_at')
    return render(request, 'about.html', {
        'services': services,
        'projects': projects,
        'featured_project': projects.first(),
    })


def journal(request):
    posts = list(JournalPost.objects.filter(is_published=True))
    categories = []
    seen = set()
    for post in posts:
        slug = post.category_slug
        if slug and slug not in seen:
            seen.add(slug)
            categories.append({'name': post.category, 'slug': slug})
    categories.sort(key=lambda item: item['name'].lower())

    selected = request.GET.get('category', 'all')
    if selected != 'all' and selected not in seen:
        selected = 'all'

    return render(request, 'journal.html', {
        'posts': posts,
        'categories': categories,
        'selected_category': selected,
    })


def journal_detail(request, slug):
    post = get_object_or_404(JournalPost, slug=slug, is_published=True)
    others = JournalPost.objects.filter(is_published=True).exclude(pk=post.pk)
    related = list(others.filter(category__iexact=post.category)[:4]) if post.category else []
    if len(related) < 4:
        related_ids = [item.pk for item in related]
        related.extend(others.exclude(pk__in=related_ids)[: 4 - len(related)])

    share_url = request.build_absolute_uri()
    return render(request, 'journal_detail.html', {
        'post': post,
        'blocks': post.content_blocks(),
        'related_posts': related,
        'share_url': share_url,
        'category_slug': slugify(post.category) if post.category else '',
    })


def contact(request):
    form_type = 'brief'
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        form_type = 'quick' if request.POST.get('form_type') == 'quick' else 'brief'
        if form.is_valid():
            form.save()
            messages.success(request, "Message received. We will respond within 24 hours.")
            return redirect('contact')
    else:
        initial = {}
        interest = request.GET.get('interest', '')
        if interest.isdigit() and Service.objects.filter(pk=interest).exists():
            initial['service_interest'] = interest
        form = InquiryForm(initial=initial)

    return render(request, 'contact.html', {
        'form': form,
        'form_type': form_type,
        'contact_services': Service.objects.all(),
    })