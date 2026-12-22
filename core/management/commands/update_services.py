from django.core.management.base import BaseCommand
from django.utils.text import slugify

from core.models import Project, Service


SERVICES = [
    {
        'order': 1,
        'previous_names': ['Web Development', 'Software & Web Development'],
        'name': 'Software & Web Development',
        'creative_tag': 'Software',
        'short_description': 'Grow your online presence and win customers with websites, shops and apps that turn visitors into enquiries, bookings and sales.',
        'full_description': 'Grow your online presence and win customers with websites, shops and apps that turn visitors into enquiries, bookings and sales.',
        'features_list': [
            'Websites that bring you enquiries, not just visitors',
            'Online shops and bookings with M-Pesa built in',
            'Apps your customers use every day',
            'Business systems that replace paper and spreadsheets',
            'Your tools connected, so data is typed once',
            'Fast, safe sites kept up to date every month',
            'Google set up so customers can find you',
        ],
    },
    {
        'order': 2,
        'previous_names': ['AI Solutions & Workflow Automation'],
        'name': 'AI Solutions & Workflow Automation',
        'creative_tag': 'AI',
        'short_description': 'Save hours every week by letting AI and automation handle the repetitive work, so your team can focus on customers.',
        'full_description': 'Save hours every week by letting AI and automation handle the repetitive work, so your team can focus on customers.',
        'features_list': [
            'Customers answered instantly, day and night',
            'Repetitive admin done automatically',
            'AI assistants trained on your own documents',
            'Follow-ups sent by SMS, email and WhatsApp on time',
            'Reports that build themselves',
            'Clear advice on where AI pays off for you',
            'A team trained to use it with confidence',
        ],
    },
    {
        'order': 3,
        'previous_names': ['Networking & IT Infrastructure', 'Networking, Security & IT Infrastructure'],
        'name': 'Networking, Security & IT Infrastructure',
        'creative_tag': 'Infra',
        'short_description': 'Stay connected and protected: fast, reliable networks, IT that just works, and cameras that keep your home, shop or office safe day and night.',
        'full_description': 'Stay connected and protected: fast, reliable networks, IT that just works, and cameras that keep your home, shop or office safe day and night.',
        'features_list': [
            'Office-wide Wi-Fi that never drops',
            'Neat, reliable cabling that lasts',
            'Cameras you can watch from your phone',
            'Alerts the moment something happens',
            'Servers and cloud systems that stay up',
            'Problems fixed before your team notices',
            'Backups that bring you back after any failure',
        ],
    },
    {
        'order': 4,
        'previous_names': ['Creative Design & Branding', 'Creative Design, Media & Printing'],
        'name': 'Creative Design, Media & Printing',
        'creative_tag': 'Creative',
        'short_description': 'Look like the leader in your market, with a brand, photos and video that make people stop scrolling and start buying.',
        'full_description': 'Look like the leader in your market, with a brand, photos and video that make people stop scrolling and start buying.',
        'features_list': [
            'A brand customers remember and trust at first sight',
            'Designs that keep you consistent everywhere',
            'Photos that make customers want to visit or buy',
            'Video that tells your story and sells',
            'Reels sized for every channel you use',
            'Brochures and presentations that close deals',
            'Print and signage that gets you noticed',
        ],
    },
    {
        'order': 5,
        'previous_names': ['Online Business Development', 'Online Business Development & Growth'],
        'name': 'Online Business Development & Growth',
        'creative_tag': 'Growth',
        'short_description': 'Grow your business digitally: be the business people find first, show up every day on social media, and turn followers into paying customers.',
        'full_description': 'Grow your business digitally: be the business people find first, show up every day on social media, and turn followers into paying customers.',
        'features_list': [
            'A clear plan to grow sales online',
            'More enquiries from your website and social media',
            'Ads that track every shilling back to sales',
            'A social media presence that grows every month',
            'First place in local Google searches',
            'A steady flow of new leads',
            'Monthly numbers that show what is working',
        ],
    },
    {
        'order': 6,
        'previous_names': ['IT Consulting & Digital Transformation'],
        'name': 'IT Consulting & Digital Transformation',
        'creative_tag': 'Consult',
        'short_description': 'Make every technology shilling count, with clear advice and hands-on delivery that gets your projects done on time.',
        'full_description': 'Make every technology shilling count, with clear advice and hands-on delivery that gets your projects done on time.',
        'features_list': [
            'A clear picture of your systems and what to fix first',
            'The right tools, chosen without vendor pressure',
            'A smooth move to the cloud',
            'Protection from cyber threats and data leaks',
            'Projects delivered on time and on budget',
            'Email and teamwork tools set up properly',
            'A team that knows how to use the tools',
        ],
    },
]

PROJECT_SERVICE_MAP = {
    'E-Vuka Payment Engine': 'Software & Web Development',
    'Extra Paints Digital': 'Software & Web Development',
    'LogiTrack Fleet IoT': 'Software & Web Development',
    'SafeNet Corp Audit': 'Networking, Security & IT Infrastructure',
    'Kanalona SACCO': 'Creative Design, Media & Printing',
    'Apex Law Partners': 'Creative Design, Media & Printing',
}


class Command(BaseCommand):
    help = 'Update the service catalogue to match the current company overview'

    def handle(self, *args, **kwargs):
        services_by_name = {}

        for data in SERVICES:
            service = Service.objects.filter(name__in=data['previous_names']).first()
            if service is None:
                service = Service()

            service.order = data['order']
            service.name = data['name']
            service.slug = slugify(data['name'])
            service.creative_tag = data['creative_tag']
            service.short_description = data['short_description']
            service.full_description = data['full_description']
            service.features_list = data['features_list']
            service.save()

            services_by_name[service.name] = service
            self.stdout.write(f"Saved service: {service.name}")

        for project in Project.objects.all():
            target_name = PROJECT_SERVICE_MAP.get(project.title)
            if not target_name:
                continue
            project.service = services_by_name[target_name]
            project.save(update_fields=['service'])
            self.stdout.write(f"Linked {project.title} -> {target_name}")

        leftover = Service.objects.exclude(name__in=services_by_name.keys())
        if leftover.exists():
            names = ', '.join(leftover.values_list('name', flat=True))
            self.stdout.write(self.style.WARNING(f'Leftover services still in the database: {names}'))

        self.stdout.write(self.style.SUCCESS('Service catalogue updated.'))
