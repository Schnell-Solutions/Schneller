from datetime import date

from django.core.management.base import BaseCommand

from core.models import JournalPost


POSTS = [
    {
        'title': 'Choosing the right system for how your organisation works',
        'slug': 'choosing-the-right-system-for-how-your-organisation-works',
        'category': 'Software',
        'published_at': date(2026, 12, 15),
        'cover_image': 'projects/hero/evuka_hero.jpg',
        'excerpt': 'A practical look at deciding between custom software, an existing platform, and the integrations that connect them.',
        'body': """Before a line of code is written, there is a simpler question to answer: how does the organisation actually work today, and where does that work slow down?

Custom business software, mobile applications, websites and online stores can all solve real problems. The useful choice depends on the work they need to support, the people who will use them, and how much the process is likely to change.

---

## Start with the work, not the tool

It is easy to begin with a product name or a feature list. It is more useful to begin with the tasks people repeat every day. Orders that are copied between spreadsheets, approvals that wait in inboxes, and reports assembled by hand all point to where a system could help.

When those steps are written down, the requirements become clearer. Some organisations need a custom business system or an ERP and POS setup built around their own process. Others are better served by a well-configured content management system, an e-commerce platform, or an integration between tools they already use.

## What a good fit looks like

- The system follows the way the team works, with as few unnecessary steps as possible.
- Information is entered once and is available where people need it.
- The platform can connect to other systems through APIs when that saves manual work.
- Hosting, maintenance and performance are planned from the beginning, so the system stays dependable after launch.

![Software project interface](/media/projects/hero/extrapaints_hero.jpg)

## Plan for what comes after launch

A system keeps changing after it goes live. New users join, products change, and reports need to answer new questions. Maintenance and performance optimisation are part of keeping software useful, which is why they belong in the plan alongside development.

> A system is useful when it makes daily operations simpler and gives the organisation room to grow.
>> Schnell Solutions
>> Software & Web Development

If you are comparing options for a new system, start by describing the work it needs to make easier. That conversation usually shows which approach fits.""",
    },
    {
        'title': 'Where AI automation saves time, and where people should stay involved',
        'slug': 'where-ai-automation-saves-time-and-where-people-should-stay-involved',
        'category': 'AI',
        'published_at': date(2026, 12, 8),
        'cover_image': 'projects/hero/logitrack_hero.jpg',
        'excerpt': 'How to find repetitive work that automation can handle, while keeping judgement with the people responsible for it.',
        'body': """Automation is most useful when it takes repetitive work off a team's hands and leaves people with the decisions that need their judgement.

The starting point is rarely the technology. It is the routine: the messages that arrive every day, the documents that need to be searched, and the updates that are copied from one place to another.

---

## Look for repeated, predictable tasks

Tasks that follow the same steps each time are good candidates for automation. Customer questions that come up often can be handled by an AI chatbot or support assistant. Reminders and updates can be sent through automated SMS, email and WhatsApp workflows. Documents can be organised in a knowledge base so answers are easier to find.

### Common places to begin

- Answering frequent customer questions and passing complex requests to a person.
- Moving information between forms, inboxes and business systems.
- Searching internal documents through a knowledge base.
- Preparing regular reports from data the organisation already collects.

## Keep people responsible for judgement

Some work depends on context, relationships and accountability. Automation can prepare information for those decisions, but the decision itself should stay with the people responsible for it. Clear handovers matter: a customer should be able to reach a person when a request needs more care, and a team should know when an automated step has run.

![Workflow and reporting](/media/projects/hero/logitrack_hero.jpg)

## Check readiness before building

An AI readiness assessment helps show which processes are ready, what data is available, and what staff need to know to use new tools confidently. Training is part of adoption. A tool that people understand is more likely to become part of daily work.

> Practical automation saves time and reduces manual work, while people remain responsible for the decisions that matter.
>> Schnell Solutions
>> AI Solutions & Workflow Automation

A good first project is small enough to review, useful enough to notice, and clear about where a person takes over.""",
    },
    {
        'title': 'Building infrastructure that stays reliable as an organisation grows',
        'slug': 'building-infrastructure-that-stays-reliable-as-an-organisation-grows',
        'category': 'Infrastructure',
        'published_at': date(2026, 11, 27),
        'cover_image': 'projects/hero/safenet_hero.jpg',
        'excerpt': 'Networks, cabling, servers, surveillance and backups work best when they are planned as one environment.',
        'body': """Reliable technology depends on the infrastructure underneath it. Networks, cabling, servers, cloud services, security and backups all affect whether people can do their work without interruption.

When each part is planned separately, gaps appear between them. Planning them together makes the environment easier to maintain and easier to expand.

---

## Design the network around how the space is used

Network design starts with the building and the people in it. Offices, shops, warehouses and homes have different needs for wired connections, Wi-Fi coverage and links between locations. Structured cabling and fiber optic infrastructure provide the physical foundation those connections rely on.

## Treat security and visibility as part of the same plan

CCTV surveillance and access control are often installed alongside the network. Server installation and administration, cloud infrastructure, and network monitoring also belong in the same picture. Seeing them together helps identify what needs protection, who needs access, and how problems will be noticed.

![Infrastructure and security](/media/projects/hero/download.jpeg)

### Questions worth answering early

- Which locations and devices need to connect, now and later?
- How will the network be monitored, and who responds when something fails?
- Where is important data stored, and how often is it backed up?
- How would the organisation recover if a server, connection or site became unavailable?

## Prepare for recovery

Data backup and disaster recovery give an organisation a way to continue after a failure. A backup is useful only if it can be restored, so recovery should be considered when the infrastructure is designed.

> Reliable infrastructure is easier to support when the network, security, servers and backups are designed to work together.
>> Schnell Solutions
>> Networking, Security & IT Infrastructure

Whether the project is commercial or residential, the aim is the same: an environment that is dependable today and ready for what comes next.""",
    },
    {
        'title': 'Keeping a brand consistent from the screen to the printed page',
        'slug': 'keeping-a-brand-consistent-from-the-screen-to-the-printed-page',
        'category': 'Creative',
        'published_at': date(2026, 11, 18),
        'cover_image': 'projects/hero/kanalona_hero.jpg',
        'excerpt': 'A brand is easier to recognise when its identity, digital design, media and printed materials follow the same direction.',
        'body': """People meet a brand in many places. They see a logo, visit a website, watch a video, receive a brochure, or notice a sign. Each of those moments should feel like it comes from the same organisation.

Consistency does not mean every piece looks identical. It means the identity, message and visual choices support each other wherever they appear.

---

## Begin with a clear identity

Logo design, brand identity and corporate branding give later work a foundation. When colours, typography, imagery and tone are agreed, graphic design, interfaces, photography and printed materials can follow the same direction.

## Carry the identity through media

Commercial photography, product shoots, business videography and promotional video production show the organisation in motion and in context. Video editing, motion graphics and post-production shape that material into something clear and finished. These pieces work best when they share the visual language of the brand.

![Brand and print work](/media/projects/hero/apex_hero.jpg)

## Include physical production

Marketing collateral, brochures and presentations carry the brand into meetings and events. Commercial printing, branding and signage bring it into physical spaces. Planning print alongside digital work helps avoid mismatched colours, layouts and messages.

### A simple consistency check

- Does the logo appear in the agreed form across digital and printed materials?
- Do colours and type stay recognisable from the website to the brochure?
- Do photographs and videos reflect the same character as the rest of the brand?
- Are signs and printed pieces prepared for the way they will be produced?

> A brand becomes easier to recognise when design, media and print are developed as parts of one identity.
>> Schnell Solutions
>> Creative Design, Media & Printing

Bringing these disciplines together makes it easier to keep the organisation's presence consistent as new materials are created.""",
    },
    {
        'title': 'Turning online visibility into steady customer enquiries',
        'slug': 'turning-online-visibility-into-steady-customer-enquiries',
        'category': 'Growth',
        'published_at': date(2026, 11, 6),
        'cover_image': 'projects/gallery/1_Instagram.jpg',
        'excerpt': 'Visibility matters most when it leads people toward a clear next step, and when results can be measured.',
        'body': """Being visible online is useful when it helps the right people find a business and take the next step. Search, social media, advertising and the website each play a part, and they work better when they point in the same direction.

Growth planning connects those activities to what the business wants to achieve.

---

## Decide what growth should look like

Digital business strategy starts with goals. A business might want more enquiries, more online sales, or stronger awareness among a particular audience. Those goals guide where effort should go and how progress will be measured.

## Make the path to enquiry clear

Search engine optimisation helps people discover a business when they are looking for what it offers. Social media management and content strategy keep the conversation going. Paid advertising can reach specific audiences more quickly.

Once someone arrives, the website or online store needs to make the next step easy. E-commerce consulting and sales funnel setup focus on that path, from the first visit to a purchase or enquiry.

![Online presence](/media/projects/gallery/abstract-elegant-white-and-gray-background-abstract-white-pattern-squar_fzlkrLw.jpg)

### Areas that support steady acquisition

- Digital marketing and paid advertising campaigns aimed at the right audience.
- Social media content that reflects what the business offers.
- Search visibility for the services and products people look for.
- Lead generation that gives interested visitors a clear way to get in touch.
- Analytics that show which activities bring useful enquiries.

## Measure and adjust

Business process digitalisation and analytics help show what is working. Reviewing results regularly makes it possible to improve campaigns, content and the customer journey over time.

> Online growth is easier to sustain when visibility, the customer journey and measurement are planned together.
>> Schnell Solutions
>> Online Business Development & Growth

The goal is consistent customer acquisition, supported by work that can be understood and improved.""",
    },
    {
        'title': 'Planning technology investments before committing to them',
        'slug': 'planning-technology-investments-before-committing-to-them',
        'category': 'Consulting',
        'published_at': date(2026, 10, 23),
        'cover_image': 'projects/hero/apex_hero.jpg',
        'excerpt': 'Assessments, roadmaps and clear oversight help organisations choose technology that fits their needs.',
        'body': """Technology decisions can shape how an organisation works for years. Choosing a system, moving to the cloud, or introducing new workplace tools goes more smoothly when the decision is based on a clear understanding of current needs.

Consulting helps organisations make those choices with the information they need.

---

## Understand the current situation

An IT assessment or system audit shows what is already in place, what works well, and where problems occur. That picture makes it easier to decide what should change first and what can wait.

A roadmap then turns those findings into a sequence of practical steps, with priorities that match the organisation's goals and resources.

## Compare options carefully

Technology consulting and vendor selection involve comparing products and providers against the organisation's requirements. Cost matters, but so do support, security, compatibility and how easily the team can adopt the tool.

### Decisions that benefit from planning

- Cloud adoption and migration.
- Cybersecurity consulting and compliance.
- Microsoft 365 and workspace deployment.
- Selecting software and technology vendors.
- Preparing staff through training and capacity building.

![Planning and consultation](/media/projects/gallery/apex_1.jpg)

## Keep projects on course

IT project management and technical oversight help keep implementation aligned with the original goals. Regular checks make it easier to spot delays, clarify responsibilities and confirm that the result meets the organisation's needs.

> Informed technology investments begin with understanding the organisation, then choosing and delivering what fits it.
>> Schnell Solutions
>> IT Consulting & Digital Transformation

Training helps the investment last. When people know how to use new systems, the organisation gets more value from the technology it has chosen.""",
    },
]


class Command(BaseCommand):
    help = 'Add starter journal articles without changing articles that already exist.'

    def handle(self, *args, **options):
        created = 0
        for data in POSTS:
            _, was_created = JournalPost.objects.get_or_create(
                slug=data['slug'],
                defaults={**data, 'is_published': True},
            )
            if was_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(
            f'Journal articles created: {created}. Total: {JournalPost.objects.count()}.'
        ))
