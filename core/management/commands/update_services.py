from django.core.management.base import BaseCommand
from django.utils.text import slugify

from core.models import Project, Service


SERVICES = [
    {
        'order': 1,
        'previous_names': ['Web Development', 'Software & Web Development'],
        'name': 'Software & Web Development',
        'creative_tag': 'Software',
        'short_description': 'Building scalable digital products, custom business systems, and web platforms that help organisations operate efficiently.',
        'full_description': 'Building scalable digital products, custom business systems, and web platforms that help organisations operate efficiently.',
        'features_list': [
            'Custom business software & ERP/POS systems',
            'Mobile application development (Android & iOS)',
            'Corporate, institutional, and business websites',
            'E-commerce platforms and online stores',
            'Custom web applications & API integrations',
            'CMS development (WordPress and other platforms)',
            'Hosting, maintenance, and performance optimisation',
        ],
    },
    {
        'order': 2,
        'previous_names': ['AI Solutions & Workflow Automation'],
        'name': 'AI Solutions & Workflow Automation',
        'creative_tag': 'AI',
        'short_description': 'Integrating practical artificial intelligence and automation into daily business operations to save time and reduce manual work.',
        'full_description': 'Integrating practical artificial intelligence and automation into daily business operations to save time and reduce manual work.',
        'features_list': [
            'AI chatbots & customer support assistants',
            'Business process & workflow automation',
            'AI agents & custom LLM integrations',
            'Knowledge bases & document intelligence (RAG)',
            'Automated SMS, email & WhatsApp workflows',
            'Data analysis, reporting & predictive tools',
            'AI readiness assessments & staff training',
        ],
    },
    {
        'order': 3,
        'previous_names': ['Networking & IT Infrastructure', 'Networking, Security & IT Infrastructure'],
        'name': 'Networking, Security & IT Infrastructure',
        'creative_tag': 'Infra',
        'short_description': 'Designing, installing, and maintaining reliable physical and cloud IT environments—including structured cabling and surveillance for commercial and residential projects.',
        'full_description': 'Designing, installing, and maintaining reliable physical and cloud IT environments—including structured cabling and surveillance for commercial and residential projects.',
        'features_list': [
            'Network design & implementation (LAN, WAN, Wi-Fi)',
            'Fiber optic cabling & structured infrastructure',
            'CCTV surveillance & access control systems',
            'Server installation, setup & administration',
            'Cloud infrastructure, migration & management',
            'Network security, monitoring & IT support',
            'Data backup & disaster recovery solutions',
        ],
    },
    {
        'order': 4,
        'previous_names': ['Creative Design & Branding', 'Creative Design, Media & Printing'],
        'name': 'Creative Design, Media & Printing',
        'creative_tag': 'Creative',
        'short_description': 'Operating as a full-service creative agency covering visual branding, commercial media production, and physical print execution.',
        'full_description': 'Operating as a full-service creative agency covering visual branding, commercial media production, and physical print execution.',
        'features_list': [
            'Logo design, brand identity & corporate branding',
            'Graphic design, illustrations & UI/UX interfaces',
            'Commercial photography & product shoots',
            'Business videography & promotional video production',
            'Video editing, motion graphics & post-production',
            'Marketing collateral, brochures & presentations',
            'Commercial printing, branding & signage production',
        ],
    },
    {
        'order': 5,
        'previous_names': ['Online Business Development', 'Online Business Development & Growth'],
        'name': 'Online Business Development & Growth',
        'creative_tag': 'Growth',
        'short_description': 'Helping businesses launch, market, and scale their presence in the digital marketplace to drive consistent customer acquisition.',
        'full_description': 'Helping businesses launch, market, and scale their presence in the digital marketplace to drive consistent customer acquisition.',
        'features_list': [
            'Digital business strategy & growth planning',
            'E-commerce consulting & sales funnel setup',
            'Digital marketing & paid advertising campaigns',
            'Social media management & content strategy',
            'Search engine optimisation (SEO) & visibility',
            'Online customer acquisition & lead generation',
            'Business process digitalisation & analytics',
        ],
    },
    {
        'order': 6,
        'previous_names': ['IT Consulting & Digital Transformation'],
        'name': 'IT Consulting & Digital Transformation',
        'creative_tag': 'Consult',
        'short_description': 'Providing strategic and technical guidance to help organisations make informed technology investments and execute projects smoothly.',
        'full_description': 'Providing strategic and technical guidance to help organisations make informed technology investments and execute projects smoothly.',
        'features_list': [
            'IT assessments, system audits & roadmaps',
            'Technology consulting & vendor selection',
            'Cloud adoption & migration strategies',
            'Cybersecurity consulting & compliance',
            'IT project management & technical oversight',
            'Microsoft 365 & workspace deployment',
            'Technology training & capacity building',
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
