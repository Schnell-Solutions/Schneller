import os
import random
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
from core.models import Service, Project, ProjectImage


class Command(BaseCommand):
    help = 'Populate the database with 6 realistic Schnell agency projects'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Deleting old data...'))
        ProjectImage.objects.all().delete()
        Project.objects.all().delete()
        Service.objects.all().delete()

        # --- HELPER: GENERATE IMAGES ---
        def generate_image(name, color, size=(1920, 1080), text=None):
            """Generates a solid color image with text for testing"""
            img = Image.new('RGB', size, color=color)
            if text:
                d = ImageDraw.Draw(img)
                # Try to load a default font, otherwise use default
                try:
                    font = ImageFont.truetype("arial.ttf", 100)
                except IOError:
                    font = ImageFont.load_default()

                # Draw text in center (roughly)
                d.text((size[0] / 4, size[1] / 2), text, fill=(255, 255, 255))

            f = BytesIO()
            img.save(f, format='JPEG')
            return ContentFile(f.getvalue(), name=f"{name}.jpg")

        self.stdout.write('Creating Services...')

        # --- 1. CREATE SERVICES ---
        svc_dev = Service.objects.create(
            name="Software & Web Development",
            creative_tag="Software",
            short_description="Building scalable digital products, custom business systems, and web platforms that help organisations operate efficiently.",
            full_description="Building scalable digital products, custom business systems, and web platforms that help organisations operate efficiently.",
            features_list=["Custom business software & ERP/POS systems", "Mobile application development (Android & iOS)", "Corporate, institutional, and business websites", "E-commerce platforms and online stores", "Custom web applications & API integrations", "CMS development (WordPress and other platforms)", "Hosting, maintenance, and performance optimisation"],
            order=1
        )

        Service.objects.create(
            name="AI Solutions & Workflow Automation",
            creative_tag="AI",
            short_description="Integrating practical artificial intelligence and automation into daily business operations to save time and reduce manual work.",
            full_description="Integrating practical artificial intelligence and automation into daily business operations to save time and reduce manual work.",
            features_list=["AI chatbots & customer support assistants", "Business process & workflow automation", "AI agents & custom LLM integrations", "Knowledge bases & document intelligence (RAG)", "Automated SMS, email & WhatsApp workflows", "Data analysis, reporting & predictive tools", "AI readiness assessments & staff training"],
            order=2
        )

        svc_infra = Service.objects.create(
            name="Networking, Security & IT Infrastructure",
            creative_tag="Infra",
            short_description="Designing, installing, and maintaining reliable physical and cloud IT environments—including structured cabling and surveillance for commercial and residential projects.",
            full_description="Designing, installing, and maintaining reliable physical and cloud IT environments—including structured cabling and surveillance for commercial and residential projects.",
            features_list=["Network design & implementation (LAN, WAN, Wi-Fi)", "Fiber optic cabling & structured infrastructure", "CCTV surveillance & access control systems", "Server installation, setup & administration", "Cloud infrastructure, migration & management", "Network security, monitoring & IT support", "Data backup & disaster recovery solutions"],
            order=3
        )

        svc_brand = Service.objects.create(
            name="Creative Design, Media & Printing",
            creative_tag="Creative",
            short_description="Operating as a full-service creative agency covering visual branding, commercial media production, and physical print execution.",
            full_description="Operating as a full-service creative agency covering visual branding, commercial media production, and physical print execution.",
            features_list=["Logo design, brand identity & corporate branding", "Graphic design, illustrations & UI/UX interfaces", "Commercial photography & product shoots", "Business videography & promotional video production", "Video editing, motion graphics & post-production", "Marketing collateral, brochures & presentations", "Commercial printing, branding & signage production"],
            order=4
        )

        Service.objects.create(
            name="Online Business Development & Growth",
            creative_tag="Growth",
            short_description="Helping businesses launch, market, and scale their presence in the digital marketplace to drive consistent customer acquisition.",
            full_description="Helping businesses launch, market, and scale their presence in the digital marketplace to drive consistent customer acquisition.",
            features_list=["Digital business strategy & growth planning", "E-commerce consulting & sales funnel setup", "Digital marketing & paid advertising campaigns", "Social media management & content strategy", "Search engine optimisation (SEO) & visibility", "Online customer acquisition & lead generation", "Business process digitalisation & analytics"],
            order=5
        )

        Service.objects.create(
            name="IT Consulting & Digital Transformation",
            creative_tag="Consult",
            short_description="Providing strategic and technical guidance to help organisations make informed technology investments and execute projects smoothly.",
            full_description="Providing strategic and technical guidance to help organisations make informed technology investments and execute projects smoothly.",
            features_list=["IT assessments, system audits & roadmaps", "Technology consulting & vendor selection", "Cloud adoption & migration strategies", "Cybersecurity consulting & compliance", "IT project management & technical oversight", "Microsoft 365 & workspace deployment", "Technology training & capacity building"],
            order=6
        )

        self.stdout.write('Creating 6 Projects...')

        # --- 2. CREATE PROJECTS ---

        # === PROJECT 1: E-VUKA (Fintech / Dev) ===
        p1 = Project.objects.create(
            title="E-Vuka Payment Engine",
            client="Fintech Kenya Ltd",
            service=svc_dev,
            layout_type="TECH_STACK",
            summary="A high-volume payment processing engine for retail vendors.",
            challenge="The client's legacy PHP system failed during peak hours (6-8 PM) with 15% transaction drops. They needed a system capable of handling 500 TPS (Transactions Per Second).",
            solution="We re-engineered the core using Django and Celery for async processing. We implemented Redis for session caching and moved the database to a sharded PostgreSQL cluster.",
            result="Latency dropped to 85ms. Uptime increased to 99.99%.",
            specs={
                "Backend": "Django 5.0",
                "Database": "PostgreSQL",
                "Infra": "Docker / AWS",
                "Latency": "85ms"
            },
            accent_color="#0047FF",  # Schnell Blue
            year="2025",
            is_featured=True
        )
        p1.hero_image.save("evuka_hero.jpg", generate_image("evuka", "#0047FF", text="E-VUKA"))
        p1.save()

        # === PROJECT 2: EXTRA PAINTS (Manufacturing / Infra+SEO) ===
        p2 = Project.objects.create(
            title="Extra Paints Digital",
            client="Extra Paints Mfg",
            service=svc_dev,
            layout_type="CASE_STUDY",
            summary="Digitizing inventory logic for a leading paint manufacturer.",
            challenge="Retailers had no visibility of stock levels, leading to lost sales and manual phone calls. The client also had zero SEO presence for industrial keywords.",
            solution="We built a lightweight, SEO-optimized catalog using Django Templates. We also set up a local server at their HQ to sync inventory data to the cloud in real-time.",
            result="Organic traffic up 45%. B2B orders increased by 30% in Q1.",
            specs={
                "Focus": "SEO / Logic",
                "Stack": "Django + HTMX",
                "Metric": "+45% Traffic"
            },
            accent_color="#FF5500",  # Orange
            year="2025",
            is_featured=True
        )
        p2.hero_image.save("extrapaints_hero.jpg", generate_image("extra", "#FF5500", text="EXTRA PAINTS"))
        p2.save()

        # === PROJECT 3: KANALONA SACCO (Finance / Branding) ===
        p3 = Project.objects.create(
            title="Kanalona SACCO",
            client="Kanalona",
            service=svc_brand,
            layout_type="VISUAL_GALLERY",
            summary="Visual identity overhaul for a financial institution.",
            challenge="The old brand looked outdated (1990s aesthetic) and did not communicate 'trust' or 'digital readiness' to younger members.",
            solution="We created a modern, geometric identity system rooted in a deep green palette symbolizing growth and stability. We delivered a full UI kit for their mobile banking app.",
            specs={
                "Deliverables": "Identity, Print, UI",
                "Font": "Manrope / Inter",
                "Primary Color": "#064E3B"
            },
            accent_color="#064E3B",  # Deep Green
            year="2024",
            is_featured=True
        )
        p3.hero_image.save("kanalona_hero.jpg", generate_image("kanalona", "#064E3B", text="KANALONA"))
        p3.save()

        # === PROJECT 4: LOGITRACK (Logistics / Dev / IoT) ===
        p4 = Project.objects.create(
            title="LogiTrack Fleet IoT",
            client="Swift Haulage",
            service=svc_dev,
            layout_type="TECH_STACK",
            summary="Real-time GPS tracking dashboard for a fleet of 50 trucks.",
            challenge="The client needed to track fuel consumption and location in real-time to prevent theft. Existing off-the-shelf solutions were too expensive per unit.",
            solution="We built a custom dashboard using React and Django Channels (WebSockets). We integrated with hardware GPS trackers to feed data into a TimescaleDB database for historical analysis.",
            result="Fuel theft reduced by 20% in the first month.",
            specs={
                "Protocol": "MQTT / WebSockets",
                "Frontend": "React.js",
                "Database": "TimescaleDB",
                "Hardware": "Teltonika GPS"
            },
            accent_color="#7C3AED",  # Violet
            year="2024",
            is_featured=False
        )
        p4.hero_image.save("logitrack_hero.jpg", generate_image("logitrack", "#7C3AED", text="LOGITRACK"))
        p4.save()

        # === PROJECT 5: SAFENET AUDIT (Security / Infra) ===
        p5 = Project.objects.create(
            title="SafeNet Corp Audit",
            client="SafeNet Insurance",
            service=svc_infra,
            layout_type="CASE_STUDY",
            summary="Complete cybersecurity audit and network hardening for an insurance firm.",
            challenge="The client was preparing for ISO 27001 certification but had vulnerabilities in their internal Wi-Fi and employee access protocols.",
            solution="We conducted a 2-week penetration test, identified 14 critical vulnerabilities, and implemented a Zero Trust network architecture using Cisco Meraki and firewalls.",
            result="Client passed ISO 27001 certification with zero non-conformities.",
            specs={
                "Audit Type": "Penetration Test",
                "Standard": "ISO 27001",
                "Hardware": "Cisco Meraki",
                "Duration": "3 Weeks"
            },
            accent_color="#DC2626",  # Red
            year="2024",
            is_featured=False
        )
        p5.hero_image.save("safenet_hero.jpg", generate_image("safenet", "#DC2626", text="SAFENET"))
        p5.save()

        # === PROJECT 6: APEX LAW (Legal / Branding) ===
        p6 = Project.objects.create(
            title="Apex Law Partners",
            client="Apex LLP",
            service=svc_brand,
            layout_type="VISUAL_GALLERY",
            summary="Rebranding a traditional law firm for the digital age.",
            challenge="Apex wanted to move away from the 'stuffy' law firm image to appeal to tech startups and modern founders.",
            solution="We designed a minimalist, high-contrast identity using Swiss typography. We produced stationery, email signatures, and a clean content-focused website design.",
            specs={
                "Deliverables": "Logo, Stationery, Web",
                "Font": "Playfair Display",
                "Mood": "Minimal / Serious"
            },
            accent_color="#1F2937",  # Dark Gray
            year="2025",
            is_featured=False
        )
        p6.hero_image.save("apex_hero.jpg", generate_image("apex", "#1F2937", text="APEX LAW"))
        p6.save()

        # --- 3. CREATE GALLERY IMAGES (For the Branding Projects) ---
        self.stdout.write('Creating Gallery Images...')

        # Images for Kanalona
        for i in range(3):
            img = ProjectImage(project=p3, caption=f"Kanalona Asset {i + 1}")
            img.image.save(f"kanalona_{i}.jpg", generate_image(f"k_gal_{i}", "#064E3B", size=(800, 800)))
            img.save()

        # Images for Apex Law
        for i in range(3):
            img = ProjectImage(project=p6, caption=f"Apex Asset {i + 1}")
            img.image.save(f"apex_{i}.jpg", generate_image(f"a_gal_{i}", "#1F2937", size=(800, 800)))
            img.save()

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with 6 realistic projects!'))