import re

from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Service(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    creative_tag = models.CharField(max_length=50)
    short_description = models.TextField()
    full_description = models.TextField()
    features_list = models.JSONField(default=list)
    icon_code = models.CharField(max_length=50, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Project(models.Model):
    LAYOUT_CHOICES = [
        ('TECH_STACK', 'Technical Report (Dev)'),
        ('VISUAL_GALLERY', 'Visual Gallery (Branding)'),
        ('CASE_STUDY', 'Standard Case Study (SEO/Mixed)'),
    ]

    title = models.CharField(max_length=200)
    client = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name='projects')

    layout_type = models.CharField(max_length=20, choices=LAYOUT_CHOICES, default='TECH_STACK')

    # Hero Assets (Main Card)
    hero_image = models.ImageField(upload_to='projects/hero/', blank=True)
    hero_video = models.FileField(upload_to='projects/videos/', blank=True, null=True,
                                  help_text="Short .mp4 for hover preview")
    accent_color = models.CharField(max_length=7, default='#000000')

    summary = models.TextField()
    challenge = models.TextField(blank=True)
    solution = models.TextField(blank=True)
    result = models.TextField(blank=True)

    live_link = models.URLField(blank=True, null=True, help_text="Link to the live project")

    specs = models.JSONField(default=dict, blank=True)

    year = models.CharField(max_length=4, default='2025')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def homepage_tags(self):
        tags = [self.service.creative_tag]
        extra = {
            'TECH_STACK': 'Development',
            'VISUAL_GALLERY': 'Design',
            'CASE_STUDY': 'Strategy',
        }.get(self.layout_type)
        if extra and extra.lower() != (tags[0] or '').lower():
            tags.append(extra)
        return tags

    def homepage_result(self):
        if self.result:
            return self.result.split('.')[0].strip()
        deliverables = self.specs.get('Deliverables') or self.specs.get('Focus') or self.specs.get('Metric')
        if deliverables:
            return deliverables
        return self.year

    def homepage_achievements(self):
        """Return outcome highlights that have a short figure to show beside the statement.

        Sentences without a figure are left out because the outcome text already
        shows them, and repeating them in the large figure position duplicates it.
        """
        achievements = []
        if self.result:
            sentences = [part.strip(' .') for part in re.split(r'\.\s+', self.result.strip()) if part.strip(' .')]
            for sentence in sentences[:2]:
                match = re.search(
                    r'[+\-]?\d+(?:[.,]\d+)?\s?%|\d+(?:\.\d+)?\s?ms\b|ISO\s*\d+|\b\d+(?:[.,]\d+)?\b',
                    sentence,
                    re.I,
                )
                if match:
                    achievements.append({
                        'title': match.group(0),
                        'description': sentence,
                    })
            return achievements

        for key, value in self.specs.items():
            value = str(value).strip()
            if value and value.lower() != str(key).lower() and len(value) <= 24:
                achievements.append({'title': value, 'description': key})
            if len(achievements) == 2:
                break
        return achievements[:2]

    def client_initial(self):
        name = (self.client or self.title or '?').strip()
        return name[0].upper()

    def __str__(self):
        return self.title


class ProjectGallery(models.Model):
    """
    Can be an Image OR a Video.
    Used for the mixed-media grid in the detail view.
    """
    project = models.ForeignKey(Project, related_name='gallery', on_delete=models.CASCADE)

    # Allow either image or video
    image = models.ImageField(upload_to='projects/gallery/', blank=True, null=True)
    video = models.FileField(upload_to='projects/gallery/videos/', blank=True, null=True,
                             help_text="Optional .mp4 loop")

    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Project Gallery"

    def __str__(self):
        return f"Gallery Item {self.order} for {self.project.title}"


class JournalPost(models.Model):
    title = models.CharField(max_length=220)
    slug = models.SlugField(unique=True, blank=True, max_length=240)
    category = models.CharField(max_length=60, blank=True)
    excerpt = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='journal/', blank=True, null=True)
    cover_video = models.FileField(upload_to='journal/videos/', blank=True, null=True,
                                   help_text='Optional .mp4 used on the journal card')
    accent_color = models.CharField(max_length=7, default='#272824',
                                    help_text='Solid colour shown when the article has no cover image')
    author_name = models.CharField(max_length=120, default='Schnell Solutions')
    author_role = models.CharField(max_length=120, blank=True, default='Digital, technical and creative team')
    author_image = models.ImageField(upload_to='journal/authors/', blank=True, null=True)
    published_at = models.DateField()
    is_published = models.BooleanField(default=True)
    body = models.TextField(
        blank=True,
        help_text=(
            'Separate blocks with a blank line. Start a line with "## " for a heading, '
            '"### " for a subheading, "> " for a quote, ">> " for the quote attribution, '
            '"- " for a list item, or "---" for a divider. Add an image with '
            '"![Description](/media/path/to/image.jpg)".'
        ),
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_at', '-created_at']
        verbose_name = 'Journal article'
        verbose_name_plural = 'Journal articles'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    @property
    def category_slug(self):
        return slugify(self.category)

    @property
    def tags(self):
        tags = []
        if self.category:
            tags.append(self.category)
        tags.append('Journal')
        return tags

    def content_blocks(self):
        blocks = []
        image_pattern = re.compile(r'^!\[([^\]]*)\]\(([^)\s]+)\)$')
        chunks = re.split(r'\n\s*\n', (self.body or '').replace('\r\n', '\n').strip())
        for chunk in chunks:
            chunk = chunk.strip()
            if not chunk:
                continue
            lines = [line.strip() for line in chunk.split('\n') if line.strip()]
            image_match = image_pattern.match(chunk)
            if image_match:
                blocks.append({
                    'type': 'image',
                    'alt': image_match.group(1),
                    'src': self._media_url(image_match.group(2)),
                })
            elif chunk == '---':
                blocks.append({'type': 'divider'})
            elif chunk.startswith('### '):
                blocks.append({'type': 'subheading', 'text': chunk[4:].strip()})
            elif chunk.startswith('## '):
                blocks.append({'type': 'heading', 'text': chunk[3:].strip()})
            elif all(line.startswith('> ') or line.startswith('>> ') for line in lines):
                quote = ' '.join(line[2:].strip() for line in lines if line.startswith('> '))
                attribution = [line[3:].strip() for line in lines if line.startswith('>> ')]
                blocks.append({
                    'type': 'quote',
                    'text': quote.strip('“”"'),
                    'attribution': attribution[0] if attribution else '',
                    'attribution_detail': attribution[1] if len(attribution) > 1 else '',
                })
            elif all(line.startswith('- ') for line in lines):
                blocks.append({'type': 'list', 'items': [line[2:].strip() for line in lines]})
            else:
                blocks.append({
                    'type': 'paragraph',
                    'text': '\n'.join(lines),
                    'intro': not blocks,
                })
        return blocks

    @staticmethod
    def _media_url(src):
        if src.startswith(('http://', 'https://', '/')):
            return src
        return settings.MEDIA_URL.rstrip('/') + '/' + src.lstrip('/')

    def __str__(self):
        return self.title


class Inquiry(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    service_interest = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True)
    message = models.TextField()
    budget_range = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Inquiry from {self.name}"