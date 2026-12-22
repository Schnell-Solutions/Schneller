from datetime import date

from django.core.management.base import BaseCommand
from django.db import transaction

from core.models import JournalPost, Project, ProjectGallery, Service


PROJECTS = [
    {
        'slug': 'e-vuka-payment-engine',
        'title': 'E-Vuka Payment Engine',
        'client': 'Fintech Kenya Ltd',
        'service': 'software-web-development',
        'layout_type': 'TECH_STACK',
        'year': '2025',
        'is_featured': True,
        'accent_color': '#2457D6',
        'summary': 'A payment processing platform that lets retail agents accept, reconcile and settle mobile money and card payments from one system.',
        'challenge': 'Fintech Kenya supports a network of retail agents who collect payments on behalf of utility companies and small merchants. Its earlier system was built as a single application that processed every request one after another. Between 6 pm and 8 pm, when agent traffic peaked, requests queued up, some payments timed out, and the support team spent the following morning matching failed transactions against mobile money statements by hand. The operations team needed a platform that could keep up during peak hours, record every transaction reliably, and make reconciliation part of the system itself.',
        'solution': 'We rebuilt the payment engine in Django, with background tasks handled by Celery so that confirmations, notifications and settlement jobs no longer block incoming requests. Transactions are stored in PostgreSQL with a unique reference for each payment, which prevents the same payment from being recorded twice when a provider retries a callback. Redis holds short-lived session and rate-limit data. We added a reconciliation module that imports provider statements, matches them against recorded transactions, and flags any difference for the finance team to review. The platform runs in Docker containers on AWS, with monitoring that alerts the team when response times or error rates rise.',
        'result': 'Average response time during evening peak hours fell to 85ms. Uptime over the first six months after launch was 99.99%. Daily reconciliation, which previously took the finance team most of a morning, is now completed from a single report with only unmatched items needing review.',
        'specs': {
            'Backend': 'Django and Celery',
            'Database': 'PostgreSQL and Redis',
            'Infrastructure': 'Docker on AWS',
            'Integrations': 'Mobile money and card providers',
        },
        'live_link': None,
    },
    {
        'slug': 'extra-paints-digital',
        'title': 'Extra Paints Digital',
        'client': 'Extra Paints Mfg',
        'service': 'software-web-development',
        'layout_type': 'CASE_STUDY',
        'year': '2025',
        'is_featured': True,
        'accent_color': '#D95B24',
        'summary': 'A product catalogue and stock enquiry website that helps paint retailers and contractors find products and check availability before ordering.',
        'challenge': 'Extra Paints sells through a network of hardware shops and painting contractors. Retailers had no way to see which colours, pack sizes and product lines were in stock, so orders often began with phone calls to the sales office. Staff then checked the warehouse system and called back, which slowed orders and sometimes led to customers choosing another supplier. The company website also gave little information about its industrial and decorative products, so it rarely appeared when buyers searched for those products online.',
        'solution': 'We designed and built a website organised around the product range, with pages for each product line, technical data sheets, coverage guidance and colour information. The catalogue connects to the company stock system through a scheduled synchronisation, so each product page shows whether it is available from the main warehouse. Retailers can submit an order enquiry with the products and quantities they need, and the request goes directly to the sales team with the customer details attached. We structured page titles, descriptions and product content around the terms buyers use when searching, and set up hosting, backups and ongoing maintenance.',
        'result': 'Organic visits to the website increased by 45% in the six months after launch. Business orders placed through the website enquiry form rose by 30% in the first quarter. The sales team now receives product enquiries with the requested items already listed, which reduces the number of calls needed to confirm an order.',
        'specs': {
            'Platform': 'Django and HTMX',
            'Integration': 'Warehouse stock synchronisation',
            'Focus': 'Product catalogue and search visibility',
            'Support': 'Hosting and maintenance',
        },
        'live_link': 'https://extrapaints.co.ke/',
    },
    {
        'slug': 'kanalona-sacco',
        'title': 'Kanalona SACCO',
        'client': 'Kanalona SACCO',
        'service': 'creative-design-media-printing',
        'layout_type': 'VISUAL_GALLERY',
        'year': '2024',
        'is_featured': True,
        'accent_color': '#176B52',
        'summary': 'A new visual identity, printed member materials and mobile banking interface for a savings and credit co-operative preparing to serve a younger membership.',
        'challenge': 'Kanalona SACCO had used the same logo and printed materials for many years. Branch signage, membership forms, loan brochures and statements each used slightly different versions of the logo, and the overall look felt dated to prospective members who manage their savings from their phones. At the same time, the SACCO was preparing to introduce a mobile banking application and needed an identity that would work consistently on screen, on paper and on branch signage.',
        'solution': 'We began with workshops with the board and branch staff to understand what members value about the SACCO and how it wanted to be seen. From that, we developed a new logo and identity built around a deep green palette associated with growth and stability, supported by a clear type system and a set of simple graphic patterns. We produced brand guidelines covering logo use, colour, typography and photography. The identity was applied to membership forms, loan product brochures, statements, business cards, branch signage and pull-up banners, and we designed the interface screens for the mobile banking application using the same system.',
        'result': 'The SACCO launched the new identity across its branches, printed materials and mobile application at the same time. Staff now work from one set of brand guidelines, so new forms, notices and campaign materials stay consistent with the branch signage and the app.',
        'specs': {
            'Deliverables': 'Identity, guidelines, print, signage and app interface',
            'Typography': 'Manrope and Inter',
            'Primary colour': '#176B52',
            'Print': 'Forms, brochures, statements and banners',
        },
        'live_link': None,
    },
    {
        'slug': 'logitrack-fleet-iot',
        'title': 'LogiTrack Fleet IoT',
        'client': 'Swift Haulage',
        'service': 'software-web-development',
        'layout_type': 'TECH_STACK',
        'year': '2024',
        'is_featured': False,
        'accent_color': '#6D4BC3',
        'summary': 'A live fleet tracking dashboard that shows the location, routes and fuel use of 50 trucks for a haulage company operating between Nairobi, Mombasa and western Kenya.',
        'challenge': 'Swift Haulage runs a fleet of 50 trucks carrying goods on long-distance routes. Dispatchers relied on phone calls to drivers to know where vehicles were, and fuel records were kept on paper at each refuelling stop. The operations manager suspected fuel losses on some routes but had no reliable data to compare fuel purchased with distance travelled. Off-the-shelf tracking services charged a monthly fee for every vehicle and did not produce the route and fuel reports the company wanted.',
        'solution': 'We fitted the trucks with GPS tracking units that also read fuel levels, and connected them to a server that receives position and fuel data over MQTT. A dashboard built with React shows every vehicle on a live map, with its current trip, speed and fuel level. Django Channels sends updates to the dashboard in real time, and historical readings are stored in TimescaleDB so that past trips can be reviewed. The system raises an alert when fuel drops sharply while a vehicle is stationary, and it produces weekly reports comparing fuel use with distance for each truck and driver.',
        'result': 'Reported fuel losses fell by 20% in the first month after the alerts and weekly reports were introduced. Dispatchers can see the position of every truck without calling drivers, and customers asking about a delivery can be given an estimated arrival time based on the vehicle location.',
        'specs': {
            'Fleet size': '50 trucks',
            'Data connection': 'MQTT and WebSockets',
            'Frontend': 'React',
            'Database': 'TimescaleDB',
            'Tracking units': 'Teltonika GPS with fuel sensors',
        },
        'live_link': None,
    },
    {
        'slug': 'safenet-corp-audit',
        'title': 'SafeNet Corp Audit',
        'client': 'SafeNet Insurance',
        'service': 'networking-security-it-infrastructure',
        'layout_type': 'CASE_STUDY',
        'year': '2024',
        'is_featured': False,
        'accent_color': '#B8323A',
        'summary': 'A security assessment, network redesign and backup review that prepared an insurance company for its ISO 27001 certification audit.',
        'challenge': 'SafeNet Insurance handles policyholder records, claims documents and payment information across its head office and two branch offices. The company was preparing for ISO 27001 certification and asked for an independent review before the external audit. Staff and visitors shared the same office Wi-Fi, several former employees still had active accounts, and remote access to internal systems relied on shared passwords. Backups ran nightly to a drive in the server room, but nobody had tested whether the files could be restored.',
        'solution': 'Over two weeks, we reviewed the network configuration, user accounts, servers and remote access arrangements, and carried out controlled testing to confirm which weaknesses could be exploited. The review identified 14 issues that needed urgent attention. We separated staff, guest and server traffic onto different network segments, replaced shared remote access with individual accounts protected by multi-factor authentication, and removed accounts that were no longer in use. Firewall rules were tightened using the existing Cisco Meraki equipment. We moved a copy of the backups to off-site storage and ran a restore test with the IT team. We also documented access control procedures and ran a short awareness session for staff on recognising suspicious emails.',
        'result': 'SafeNet Insurance passed its ISO 27001 certification audit with no non-conformities. The IT team now reviews user accounts every month and runs a restore test from the backups each quarter.',
        'specs': {
            'Assessment': 'Network and access review with security testing',
            'Standard': 'ISO 27001',
            'Network equipment': 'Cisco Meraki',
            'Duration': '3 weeks',
        },
        'live_link': None,
    },
    {
        'slug': 'apex-law-partners',
        'title': 'Apex Law Partners',
        'client': 'Apex LLP',
        'service': 'creative-design-media-printing',
        'layout_type': 'VISUAL_GALLERY',
        'year': '2025',
        'is_featured': False,
        'accent_color': '#3D4654',
        'summary': 'A refreshed identity, stationery and website design for a commercial law firm that wanted to appeal to technology companies and growing businesses.',
        'challenge': 'Apex LLP advises businesses on commercial contracts, company formation and intellectual property. Much of its new work was coming from technology start-ups and founders, but its printed materials and online presence reflected a traditional style that did not match the way those clients work. The partners wanted the firm to look established and dependable while feeling current and approachable to younger business owners.',
        'solution': 'We developed a restrained identity based on strong typography, generous spacing and a high-contrast palette of charcoal and warm off-white. The logo was redrawn so that it remains clear at small sizes on letterheads, business cards and email signatures. We designed a stationery set including letterheads, compliment slips, envelopes, business cards and document folders, and prepared the artwork for printing. We also designed the firm website, organised around practice areas, lawyer profiles and articles that explain common legal questions for business owners, with a clear route to request a consultation.',
        'result': 'The firm introduced the new identity across its stationery, email signatures, office signage and website. Enquiries from the website now arrive through a consultation form that records the practice area, which helps the reception team direct each request to the right lawyer.',
        'specs': {
            'Deliverables': 'Logo, stationery, signage and website design',
            'Typography': 'Playfair Display with a sans-serif body face',
            'Direction': 'Minimal and confident',
            'Print': 'Letterheads, cards, folders and envelopes',
        },
        'live_link': None,
    },
    {
        'slug': 'uzima-clinic-patient-support-assistant',
        'title': 'Uzima Clinic Patient Support Assistant',
        'client': 'Uzima Family Clinic',
        'service': 'ai-solutions-workflow-automation',
        'layout_type': 'CASE_STUDY',
        'year': '2025',
        'is_featured': True,
        'accent_color': '#168A8A',
        'summary': 'A WhatsApp assistant and appointment reminder workflow that answers routine patient questions and reduces missed appointments at a family clinic with three branches.',
        'challenge': 'Uzima Family Clinic receives most patient enquiries through WhatsApp and phone calls. The reception team at each branch answered the same questions many times a day: opening hours, consultation fees, which insurance providers are accepted, which services are available, and how to book. During busy mornings, messages waited for hours before anyone replied. Patients also missed appointments because reminders depended on staff remembering to send them, and receptionists spent time calling patients to confirm bookings.',
        'solution': 'We worked with the clinic manager and reception staff to collect the questions patients ask most often and agreed on approved answers for each one. We built a WhatsApp assistant that responds to those routine questions using the approved information, including branch locations, opening hours, services and accepted insurers. When a patient asks about symptoms, test results or anything that needs clinical judgement, the assistant explains that a member of staff will respond and passes the conversation to the reception team with a short summary. Appointment bookings are recorded in the clinic system, and automated reminders are sent by WhatsApp and SMS the day before and two hours before each appointment, with an option to confirm or request a new time. We trained reception staff on how to take over conversations and update the approved answers when fees or hours change.',
        'result': 'Routine questions now receive an immediate reply at any time of day, including evenings and weekends. Missed appointments fell by 18% over the first three months of automated reminders. Reception staff spend less time repeating standard information and more time with patients who need personal attention.',
        'specs': {
            'Channels': 'WhatsApp and SMS',
            'Branches': '3 clinic locations',
            'Handover': 'Clinical questions passed to staff',
            'Training': 'Reception team sessions',
        },
        'live_link': None,
    },
    {
        'slug': 'zawadi-home-online-store',
        'title': 'Zawadi Home Online Store',
        'client': 'Zawadi Home & Living',
        'service': 'online-business-development-growth',
        'layout_type': 'CASE_STUDY',
        'year': '2025',
        'is_featured': False,
        'accent_color': '#A34D78',
        'summary': 'An online store, search optimisation and advertising programme that helped a homeware retailer move from selling through social media messages to taking orders through its own website.',
        'challenge': 'Zawadi Home & Living sells kitchenware, bedding and home décor from a shop in Nairobi. Most online sales came through Instagram and WhatsApp, where customers asked about prices and availability one message at a time. Staff copied orders into a notebook, confirmed payment by checking M-Pesa messages, and arranged delivery by phone. Orders were sometimes missed, and the business had no clear view of which products or posts led to sales. The owners wanted customers to be able to browse, pay and arrange delivery without waiting for a reply.',
        'solution': 'We set up an online store with product categories, clear product descriptions, delivery options for Nairobi and other towns, and payment by M-Pesa and card. Each order creates a record with payment status and delivery details, and customers receive an automatic confirmation. We improved product pages so they appear for searches such as bedding sets and kitchen storage, and connected the product catalogue to Google and Instagram shopping. We planned and managed paid campaigns on Instagram, Facebook and Google aimed at customers in Nairobi, and prepared a monthly content calendar for social media. Analytics were set up to show which channels bring visitors and which visits lead to purchases, and we reviewed the results with the owners every month.',
        'result': 'Within four months, 62% of online orders were placed directly through the website instead of through messages. Monthly online sales grew by 38% compared with the three months before launch. The owners can now see which campaigns and products generate sales and adjust advertising spend accordingly.',
        'specs': {
            'Store': 'E-commerce with M-Pesa and card payments',
            'Marketing': 'Search optimisation, social media and paid campaigns',
            'Channels': 'Google, Instagram and Facebook',
            'Reporting': 'Monthly analytics review',
        },
        'live_link': None,
    },
    {
        'slug': 'baraka-academy-microsoft-365-migration',
        'title': 'Baraka Academy Microsoft 365 Migration',
        'client': 'Baraka Academy',
        'service': 'it-consulting-digital-transformation',
        'layout_type': 'CASE_STUDY',
        'year': '2024',
        'is_featured': False,
        'accent_color': '#C49A24',
        'summary': 'An IT assessment, Microsoft 365 rollout and staff training programme for a private school with 85 teaching and administrative staff.',
        'challenge': 'Baraka Academy runs a primary and secondary school on one campus. Teachers kept lesson plans and student records on personal laptops and USB drives, and administrative staff shared documents by email attachment, which led to several versions of the same file. Email accounts used a mix of personal addresses and a domain hosted by a previous provider. The school board wanted a secure, shared workspace for staff, but was unsure which licences to buy, how to move existing files, and how to help teachers who were uncomfortable with new software.',
        'solution': 'We began with an assessment of the school devices, internet connection, email accounts and the way staff stored and shared files. We recommended Microsoft 365 licences suited to education, prepared a migration plan with clear stages, and agreed the plan with the school administration. We set up the school domain in Microsoft 365, created accounts for 85 staff members, and organised shared document libraries in SharePoint for each department, with access limited by role. Existing email and files were migrated in stages during school holidays to avoid disrupting teaching. Multi-factor authentication was enabled for all accounts. We ran training sessions for teachers and administrative staff covering email, Teams meetings, shared documents and file storage, and prepared short written guides for later reference.',
        'result': 'All 85 staff members now use school email accounts and shared department libraries. Administrators work from one current version of each document, and files remain available to the school when a staff member leaves. The school IT coordinator manages user accounts and permissions using the procedures agreed during the project.',
        'specs': {
            'Users': '85 staff accounts',
            'Platform': 'Microsoft 365, SharePoint and Teams',
            'Security': 'Multi-factor authentication and role-based access',
            'Training': 'Staff sessions and written guides',
        },
        'live_link': None,
    },
    {
        'slug': 'riverside-business-park-network',
        'title': 'Riverside Business Park Network',
        'client': 'Riverside Business Park',
        'service': 'networking-security-it-infrastructure',
        'layout_type': 'TECH_STACK',
        'year': '2025',
        'is_featured': False,
        'accent_color': '#4E6B2F',
        'summary': 'Structured fiber and copper cabling, office networks, CCTV surveillance and access control for a commercial property with four office blocks.',
        'challenge': 'Riverside Business Park was completing four office blocks that would be leased to different companies. Each tenant would need reliable internet and its own private network, while the property manager needed shared Wi-Fi in common areas, surveillance of entrances, parking areas and corridors, and controlled access to the buildings. Cabling had to be installed before ceilings and partitions were finished, and the property manager wanted a system that could be maintained and expanded as new tenants moved in.',
        'solution': 'We designed the network together with the contractor programme so that cabling routes were installed at the right stage of construction. Fiber optic links connect the four blocks to a central communications room, and structured Cat6 cabling runs from distribution cabinets on each floor to office outlets. Each tenant receives a separate network segment, so their traffic stays private. We installed Wi-Fi access points in lobbies, meeting areas and outdoor seating areas. A CCTV system with 64 cameras covers entrances, parking, stairwells and corridors, with recordings stored on a network video recorder in the communications room. Card-based access control was fitted at building entrances and server rooms, and the property management team can issue and cancel access cards from one system. We labelled every cable and outlet, documented the installation, and tested each connection before handover.',
        'result': 'The network, surveillance and access control systems were ready before the first tenants moved in. New tenants can be connected from the floor cabinets without new cabling between buildings, and the property manager monitors cameras and manages access cards from the central office.',
        'specs': {
            'Buildings': '4 office blocks',
            'Cabling': 'Fiber backbone and Cat6 structured cabling',
            'Surveillance': '64 CCTV cameras',
            'Access control': 'Card access at entrances and server rooms',
        },
        'live_link': None,
    },
]


POSTS = [
    {
        'slug': 'choosing-the-right-system-for-how-your-organisation-works',
        'title': 'Choosing the right system for how your organisation works',
        'category': 'Software',
        'published_at': date(2026, 12, 15),
        'accent_color': '#2457D6',
        'excerpt': 'A practical guide to deciding between custom software, an existing platform and the integrations that connect them.',
        'body': """Most conversations about new software begin with a product name. Someone has seen a system used by another company, or a supplier has offered a demonstration, and the discussion quickly turns to features and prices. Those details matter, but they are easier to judge once there is a clear picture of the work the system needs to support.

Before a line of code is written, or a licence is bought, it helps to answer a simpler question: how does the organisation work today, and where does that work slow down?

---

## Start with the work, not the tool

A useful first step is to follow a few everyday tasks from beginning to end. Take a customer order, a request for leave, a stock adjustment or a monthly report, and write down who handles it, which tools they use, and where information is copied from one place to another.

This exercise often reveals the same patterns:

- The same information is typed into a spreadsheet, then into accounting software, and then into an email.
- Approvals wait in personal inboxes, and nobody can see where a request has stopped.
- Reports are assembled by hand at the end of each month from several different files.
- Only one person knows how a particular process works, and work stops when they are away.

Each of these points shows where a system could save time. Together, they describe what the system actually needs to do.

## Custom software, existing platforms, or both

Once the work is understood, the choice of approach becomes clearer.

### When an existing platform fits

Many organisations are well served by software that already exists. A content management system such as WordPress can support a company website that staff update themselves. Established e-commerce platforms handle catalogues, payments and orders for online shops. Accounting packages cover standard bookkeeping. If a process is common across many businesses, there is usually a reliable product that handles it.

### When custom software makes sense

Custom software is worth considering when the way an organisation works is part of what makes it competitive, or when existing products force staff into awkward workarounds. A distributor with its own pricing rules, a SACCO with specific loan approval steps, or a clinic with its own patient flow may find that a system built around those processes is easier to use and cheaper to run over time.

Custom business systems, including ERP and point-of-sale systems, can bring sales, stock, purchasing and finance into one place. Mobile applications can give field staff or customers access to the same information away from the office.

### Connecting what you already have

Often the best answer is a combination. An organisation may keep its accounting software and website, and connect them through API integrations so that orders and payments move between them automatically. Integration avoids replacing systems that work well while removing the manual copying between them.

## Questions to ask before deciding

- Which tasks take the most staff time each week?
- Who will use the system every day, and how comfortable are they with technology?
- Which existing systems must the new one exchange information with?
- How is the process likely to change over the next two or three years?
- Who will maintain the system, apply updates and handle problems after launch?
- What information must be protected, and who should be allowed to see it?

## Plan for what comes after launch

A system keeps changing after it goes live. New staff join, products change, and managers ask for reports that answer new questions. Hosting, backups, security updates and performance optimisation keep software dependable, so they belong in the plan and the budget from the beginning.

It also helps to introduce a new system in stages. Starting with the process that causes the most difficulty allows staff to learn the system gradually and gives the organisation a chance to adjust before everything depends on it.

> A system is useful when it follows the way people work, removes repeated manual steps, and can change as the organisation grows.
>> Schnell Solutions
>> Software & Web Development

If you are comparing options for a new system, begin by describing the work it needs to make easier. That description usually shows which approach fits, and it gives whoever builds or supplies the system a clear basis for the project.""",
    },
    {
        'slug': 'where-ai-automation-saves-time-and-where-people-should-stay-involved',
        'title': 'Where AI automation saves time, and where people should stay involved',
        'category': 'AI',
        'published_at': date(2026, 12, 8),
        'accent_color': '#168A8A',
        'excerpt': 'How to identify repetitive work that automation can handle while keeping judgement with the people responsible for it.',
        'body': """Artificial intelligence is discussed everywhere, but for most organisations the practical question is modest: which parts of our daily work could be handled more quickly, and which parts need a person?

Automation is most useful when it takes repetitive work off a team's hands and leaves people with the decisions that need their judgement. Finding that balance starts with looking closely at the routine work itself.

---

## Look for repeated, predictable tasks

Tasks that follow the same steps each time are good candidates for automation. They usually share a few characteristics: they happen often, the inputs arrive in a similar form, and the correct response follows rules that can be written down.

Common examples include:

- Answering frequent customer questions about opening hours, prices, delivery areas or order status.
- Sending appointment reminders, payment reminders and order confirmations by SMS, email or WhatsApp.
- Copying information from forms and emails into a customer database or spreadsheet.
- Searching policies, manuals and past documents to answer internal questions.
- Preparing weekly reports from data the organisation already collects.

### Customer support assistants

An AI chatbot can answer common questions on a website or on WhatsApp at any time of day. It works best when it draws on information the organisation has approved, such as service descriptions, price lists and policies, and when it clearly hands the conversation to a member of staff if the question falls outside that information.

### Documents and knowledge bases

Many organisations hold useful knowledge in documents that are difficult to search. A knowledge base with document intelligence allows staff to ask a question in ordinary language and receive an answer drawn from those documents, with a reference to the source so the answer can be checked.

## Keep people responsible for judgement

Some work depends on context, relationships and accountability. Approving a loan, responding to a complaint from an important customer, giving medical or legal guidance, and making hiring decisions all involve judgement that should stay with the people responsible for the outcome.

Automation can still help with this work by gathering information, preparing summaries and flagging items that need attention. The decision itself remains with a person.

Clear handovers are important. Customers should be able to reach a person when their request needs more care, and staff should know when an automated step has run and what it did.

## Check readiness before building

An AI readiness assessment looks at which processes are suitable, what information is available, how accurate that information is, and what needs to be protected. It also considers the people who will use the tools.

Training is part of adoption. Staff who understand what a tool does, what it cannot do, and how to check its output are more likely to use it confidently and notice when something is wrong.

### A sensible way to start

- Choose one process that is repetitive and takes noticeable staff time.
- Agree on what a good result looks like and how it will be measured.
- Decide which situations must always be passed to a person.
- Run the automation alongside the existing process for a short period and compare results.
- Expand only after the team is satisfied with how it performs.

> Practical automation saves time and reduces manual work, while people remain responsible for the decisions that matter.
>> Schnell Solutions
>> AI Solutions & Workflow Automation

A good first project is small enough to review, useful enough for staff to notice, and clear about the point where a person takes over.""",
    },
    {
        'slug': 'building-infrastructure-that-stays-reliable-as-an-organisation-grows',
        'title': 'Building infrastructure that stays reliable as an organisation grows',
        'category': 'Infrastructure',
        'published_at': date(2026, 11, 27),
        'accent_color': '#4E6B2F',
        'excerpt': 'Why networks, cabling, servers, surveillance and backups work best when they are planned as one environment.',
        'body': """Most people only notice IT infrastructure when it stops working. The internet drops during a video call, a shared folder becomes unavailable, or camera recordings are missing when they are needed. Behind each of those problems is a network, a cable, a server or a backup that was not planned or maintained as carefully as it could have been.

Reliable technology depends on the infrastructure underneath it. Networks, cabling, servers, cloud services, security and backups all affect whether people can do their work without interruption.

---

## Design the network around how the space is used

Network design starts with the building and the people who use it. An office with many staff on video calls, a shop with card payment terminals, a warehouse with handheld scanners and a home with several connected devices each have different needs.

Points worth considering include:

- Where people work and where wireless coverage must be strong.
- Which devices need a wired connection for stability, such as servers, printers and payment terminals.
- Whether several buildings or branches need to be connected.
- How many users and devices the network must support in a few years.

Structured cabling and fiber optic links provide the physical foundation for these connections. Cabling installed neatly, labelled clearly and documented properly is far easier to troubleshoot and extend later.

## Treat security and visibility as part of the same plan

CCTV surveillance and access control are often installed alongside the network and depend on it. Cameras need network connections and storage for recordings. Access control systems need to communicate with the software that manages cards and permissions.

Servers, whether on site or in the cloud, hold the files and applications people depend on. Network security and monitoring help detect unusual activity and faults before they interrupt work.

Planning these elements together makes it easier to decide what needs protection, who should have access, and how problems will be noticed.

### Questions worth answering early

- Which locations and devices need to connect now, and which might be added later?
- Are staff, visitors and sensitive systems separated on the network?
- How will the network be monitored, and who responds when something fails?
- Where is important data stored, and how often is it backed up?
- Who can view camera recordings, and how long are they kept?
- How would the organisation continue if a server, connection or site became unavailable?

## Prepare for recovery

Data backup and disaster recovery give an organisation a way to continue after equipment failure, accidental deletion or a security incident. A common approach keeps more than one copy of important data, with at least one copy stored away from the main location or in the cloud.

A backup is only useful if it can be restored. Testing restoration from time to time confirms that the copies are complete and that staff know the steps to follow.

## Maintain what has been installed

Infrastructure needs ongoing attention. Firmware updates, checks on backup results, replacement of ageing equipment and reviews of user access all help keep the environment reliable. Regular IT support also means small issues are fixed before they become outages.

> Reliable infrastructure is easier to support when the network, security, servers and backups are designed to work together.
>> Schnell Solutions
>> Networking, Security & IT Infrastructure

Whether a project is for an office, a commercial property or a home, the aim is the same: an environment that is dependable today and ready to grow.""",
    },
    {
        'slug': 'keeping-a-brand-consistent-from-the-screen-to-the-printed-page',
        'title': 'Keeping a brand consistent from the screen to the printed page',
        'category': 'Creative',
        'published_at': date(2026, 11, 18),
        'accent_color': '#A34D78',
        'excerpt': 'A brand is easier to recognise when its identity, digital design, photography, video and printed materials follow the same direction.',
        'body': """People meet a brand in many places. They see a logo on a sign, visit a website, watch a short video, receive a brochure at a meeting, or notice a vehicle driving past. Each of those moments shapes how they remember the organisation.

When those materials look and sound different from one another, the organisation can appear less established than it is. Consistency helps people recognise the brand quickly and trust that the same organisation stands behind everything they see.

---

## Begin with a clear identity

Logo design and brand identity give all later work a foundation. A useful identity includes more than a logo. It sets out colours, typography, how images should look, and the tone used in writing.

Brand guidelines record these decisions so that anyone producing materials, whether internal staff, a printer or a partner, can apply them correctly. Guidelines are especially helpful as an organisation grows and more people create content on its behalf.

## Carry the identity into digital design

Websites, applications, social media graphics and presentations are often where people first encounter a brand. Graphic design and interface design should use the same colours, type and visual style defined in the identity, adapted to work well on screens of different sizes.

## Use photography and video that match the brand

Commercial photography, product shoots and business video show an organisation and its products as they really are. They are most effective when the lighting, settings, composition and editing reflect the character of the brand.

A premium product brand may use calm, carefully lit product photography. A community organisation may prefer natural images of people and places. Video editing, motion graphics and post-production then shape footage into finished pieces that share the same visual language.

## Include physical production

Printed materials remain important for many organisations. Brochures, business cards, presentation folders, packaging, banners and signage carry the brand into meetings, events, shops and offices.

Print introduces practical considerations that do not apply on screen. Colours can appear differently on paper, and materials, finishes and sizes affect the final result. Preparing artwork specifically for print, and checking proofs before production, helps printed pieces match the rest of the brand.

### A simple consistency check

- Does the logo appear in its approved form on the website, social media, printed materials and signage?
- Are the same colours and typefaces used across digital and printed pieces?
- Do photographs and videos reflect the same character as the rest of the brand?
- Do brochures and presentations follow the same layout principles?
- Are printed items prepared for the materials and production methods that will be used?
- Can staff find the current logo files and guidelines when they need them?

> A brand becomes easier to recognise when design, media and print are developed as parts of one identity.
>> Schnell Solutions
>> Creative Design, Media & Printing

Bringing these disciplines together makes it easier to keep an organisation's presence consistent as new materials are created over time.""",
    },
    {
        'slug': 'turning-online-visibility-into-steady-customer-enquiries',
        'title': 'Turning online visibility into steady customer enquiries',
        'category': 'Growth',
        'published_at': date(2026, 11, 6),
        'accent_color': '#D95B24',
        'excerpt': 'Visibility matters most when it leads people towards a clear next step and when the results can be measured.',
        'body': """Many businesses invest in being seen online. They post on social media, run advertisements and update their website. The number of views and followers can grow, yet enquiries and sales do not always follow.

Visibility is useful when it reaches people who are likely to become customers and gives them a clear next step. Achieving that depends on connecting search, social media, advertising and the website around the same goals.

---

## Decide what growth should look like

Digital strategy starts with goals that relate to the business. A company might want more quotation requests, more online orders, more bookings, or stronger awareness among a particular group of customers.

Clear goals make it easier to decide where to spend time and money, and they provide a way to judge whether the work is succeeding.

## Help the right people find you

### Search

Search engine optimisation helps a business appear when people look for the products and services it offers. This involves useful page content that answers the questions customers ask, clear page titles and descriptions, a website that loads quickly and works well on phones, and accurate business information on map listings.

### Social media

Social media management and content strategy keep a business present in the places where its audience spends time. Consistent posts that show products, explain services, answer common questions and share customer experiences help build familiarity over time.

### Advertising

Paid advertising on search engines and social media can reach specific audiences more quickly. Campaigns work best when each advertisement leads to a page that matches what it promised, so visitors can continue easily towards an enquiry or purchase.

## Make the next step easy

Once someone arrives on a website or online store, they should be able to understand what is offered and act without difficulty. For an online shop, this means clear product information, visible prices, trusted payment options such as M-Pesa and card, and straightforward delivery details. For a service business, it means a simple enquiry form, visible contact details and a clear explanation of what happens after someone gets in touch.

E-commerce consulting and sales funnel planning focus on this path from the first visit to a completed purchase or enquiry, and on the points where visitors tend to leave.

### Areas that support steady customer acquisition

- Advertising campaigns aimed at audiences likely to need the product or service.
- Social media content that reflects what the business offers.
- Search visibility for the terms potential customers use.
- Enquiry forms and contact options that are easy to find and complete.
- Follow-up messages for people who showed interest but did not complete a purchase.
- Analytics that show which activities lead to enquiries and sales.

## Measure and adjust

Analytics show where visitors come from, which pages they view and which actions they take. Reviewing this information regularly reveals which campaigns, content and pages bring useful enquiries, and which need improvement.

Small, regular adjustments based on these results usually achieve more than occasional large changes.

> Online growth is easier to sustain when visibility, the customer journey and measurement are planned together.
>> Schnell Solutions
>> Online Business Development & Growth

The aim is a steady flow of customers, supported by work that can be understood, measured and improved.""",
    },
    {
        'slug': 'planning-technology-investments-before-committing-to-them',
        'title': 'Planning technology investments before committing to them',
        'category': 'Consulting',
        'published_at': date(2026, 10, 23),
        'accent_color': '#C49A24',
        'excerpt': 'How assessments, roadmaps and clear oversight help organisations choose technology that fits their needs and deliver it smoothly.',
        'body': """Technology decisions can shape how an organisation works for years. A new business system, a move to cloud services, or a change in workplace tools affects budgets, staff routines and the security of information.

These decisions go more smoothly when they are based on a clear understanding of current needs and a realistic plan for implementation.

---

## Understand the current situation

An IT assessment or system audit looks at the technology an organisation already uses: devices, networks, software, accounts, data storage and security arrangements. It also looks at how staff use these tools and where they experience difficulties.

The findings show what works well, what creates risk, and what slows people down. This makes it easier to decide what should change first and what can wait.

### Turning findings into a roadmap

A roadmap arranges recommended changes into a sequence of practical steps. It sets priorities according to the organisation's goals, budget and capacity, and it identifies which projects depend on others being completed first.

## Compare options carefully

Technology consulting and vendor selection involve comparing products and suppliers against the organisation's requirements. Price is important, but other factors often determine whether an investment succeeds:

- Whether the product supports the way the organisation works.
- The quality and availability of support after purchase.
- How information is secured and where it is stored.
- Whether the product connects with systems already in use.
- The cost of licences, maintenance and future changes.
- How easily staff can learn to use it.

## Common areas that benefit from planning

### Cloud adoption

Moving files, email or applications to cloud services can improve access and reduce reliance on equipment in the office. A migration plan considers which services to move, how data will be transferred, how access will be controlled and how staff will be prepared.

### Cybersecurity and compliance

Security planning reviews how accounts are protected, how devices are updated, how data is backed up and how the organisation meets any rules that apply to the information it holds.

### Workplace tools

Deploying Microsoft 365 or similar workspace tools involves setting up accounts, email, shared document storage and collaboration tools, with permissions that match each person's role.

## Keep projects on course

IT project management and technical oversight help keep implementation aligned with the original goals. Regular progress checks make it easier to notice delays, clarify responsibilities and confirm that the result meets expectations before the project is closed.

## Prepare people to use the new technology

Training and capacity building help staff use new systems confidently. When people understand the tools available to them, the organisation gains more value from its investment, and fewer problems return to the IT team.

> Informed technology investments begin with understanding the organisation, then choosing and delivering what fits it.
>> Schnell Solutions
>> IT Consulting & Digital Transformation

Taking time to assess and plan before committing reduces the risk of buying technology that does not suit the organisation, and it gives each project a clearer path to completion.""",
    },
    {
        'slug': 'what-to-prepare-before-building-a-business-website',
        'title': 'What to prepare before building a business website',
        'category': 'Software',
        'published_at': date(2026, 10, 9),
        'accent_color': '#6D4BC3',
        'excerpt': 'The content, decisions and practical details that help a business website project run smoothly and produce a site that serves its visitors.',
        'body': """A business website is often one of the first places a potential customer looks to understand an organisation. It can explain services, show previous work, answer common questions and give visitors a simple way to get in touch.

Website projects tend to run more smoothly when some preparation happens before design begins. The preparation does not need to be complicated, but it should answer a few important questions.

---

## Know who the website is for

Different visitors come to a website with different needs. A prospective customer wants to know what is offered and whether the business can be trusted. A job applicant looks for information about the organisation. An existing customer may want contact details or support.

Listing the main groups of visitors and what each group needs helps decide which pages to include and what should appear first.

## Decide what the website should achieve

A website can support several goals, such as generating enquiries, selling products, sharing information or supporting recruitment. Choosing the main goal influences the structure of the site and the actions visitors are encouraged to take.

### Useful questions

- What should a visitor do after reading about a service?
- Which services or products matter most to the business right now?
- What questions do customers ask before they decide to buy?
- Which information do staff currently send by email that could be available on the website?

## Gather content early

Content is one of the most common causes of delay in website projects. Collecting it early keeps design and development moving.

Content to prepare may include:

- A short description of the organisation and its history.
- Descriptions of each service or product.
- Photographs of the team, premises, products or completed work.
- Logos and brand guidelines, including colours and typefaces.
- Contact details, locations and opening hours.
- Testimonials or examples of previous work, used with permission.
- Answers to frequently asked questions.

If photographs are not available, a photo shoot can be planned as part of the project so that the images match the website design.

## Think about how the website will be updated

Some organisations want staff to update news, products or prices themselves. A content management system makes this possible without technical knowledge. Deciding who will maintain the content, and how often, helps determine how the website should be built.

## Plan the practical details

### Domain and hosting

The domain name is the address people use to reach the website. Hosting keeps the website available online. Both need to be registered in the organisation's name, with renewal dates recorded so that the website does not become unavailable unexpectedly.

### Email

Business email addresses that use the organisation's domain look more professional and are often set up alongside the website.

### Security and maintenance

Websites need software updates, backups and security monitoring. Agreeing on who is responsible for maintenance before launch avoids problems later.

### Measurement

Analytics show how many people visit, which pages they read and how they found the website. Setting this up at launch provides useful information for future improvements.

> A website works best when it is planned around the people who will visit it and the actions the organisation wants them to take.
>> Schnell Solutions
>> Software & Web Development

Preparing these details in advance gives the design and development team clear direction, and it helps the finished website reflect the organisation accurately from the day it launches.""",
    },
    {
        'slug': 'signs-your-office-network-needs-attention',
        'title': 'Signs your office network needs attention',
        'category': 'Infrastructure',
        'published_at': date(2026, 9, 18),
        'accent_color': '#B8323A',
        'excerpt': 'Common warning signs that an office network, its Wi-Fi or its security arrangements need review, and what a review usually involves.',
        'body': """Office networks are often built gradually. A router is added when the internet is installed, a switch appears when more desks need connections, and wireless access points are placed wherever coverage seemed weak at the time. Each addition solves an immediate problem, but after a few years the result can be difficult to manage.

Recognising the signs of a struggling network early makes it possible to fix problems before they interrupt work for long periods.

---

## Slow or unreliable connections

Staff may notice that video calls freeze, files take a long time to open from shared folders, or cloud applications respond slowly. Sometimes the problem is the internet connection itself, but often it lies inside the office: ageing equipment, poorly placed wireless access points, or too many devices sharing one connection.

If problems happen at particular times of day or in particular parts of the office, that pattern can help identify the cause.

## Weak Wi-Fi in parts of the building

Meeting rooms, corners of the office and areas separated by thick walls often have poor wireless coverage. Adding more access points without planning can make matters worse if they interfere with each other. A coverage review shows where signal is weak and where access points should be positioned.

## Cables that are hard to trace

Network cabinets with unlabelled cables make troubleshooting slow. When a connection fails, someone has to trace cables by hand to find which desk or device is affected. Labelled cabling and an up-to-date diagram of the network save considerable time during repairs and changes.

## Visitors and staff on the same network

If visitors connect to the same Wi-Fi network that staff use for shared files and business systems, devices belonging to people outside the organisation can reach internal resources. A separate guest network keeps visitor access apart from company systems.

## Accounts and access that are no longer reviewed

Former employees sometimes keep access to email, shared files or remote connections after they leave. Shared passwords can spread beyond the people who need them. Regular reviews of user accounts and the use of multi-factor authentication reduce these risks.

## Backups that have never been tested

Many organisations run backups but have never tried restoring files from them. A backup that cannot be restored offers little protection. Testing restoration occasionally confirms that important information can be recovered.

## Equipment that no longer receives updates

Routers, firewalls and other network devices receive software updates that fix security problems. Older equipment may no longer receive these updates from the manufacturer, which leaves known weaknesses unaddressed.

### What a network review usually covers

- The internet connection and how its capacity compares with actual use.
- Routers, switches, firewalls and wireless access points, including their age and configuration.
- Cabling, labelling and the layout of network cabinets.
- Separation of staff, guest and sensitive systems.
- User accounts, passwords and remote access.
- Backup arrangements and restoration tests.
- Monitoring that alerts someone when equipment or connections fail.

> Small network problems are easier and less costly to fix when they are found through a review than when they cause an outage.
>> Schnell Solutions
>> Networking, Security & IT Infrastructure

If several of these signs sound familiar, a review of the network can show which improvements would make the biggest difference and which can be planned for later.""",
    },
]


class Command(BaseCommand):
    help = 'Populate 10 projects and 8 journal articles with detailed content, and replace images with solid colours.'

    @transaction.atomic
    def handle(self, *args, **options):
        services = {service.slug: service for service in Service.objects.all()}

        for data in PROJECTS:
            values = {key: value for key, value in data.items() if key not in ('slug', 'service')}
            values['service'] = services[data['service']]
            values['hero_image'] = ''
            values['hero_video'] = None
            Project.objects.update_or_create(slug=data['slug'], defaults=values)

        cleared_gallery = 0
        for item in ProjectGallery.objects.all():
            if item.image or item.video:
                item.image = ''
                item.video = ''
                item.save(update_fields=['image', 'video'])
                cleared_gallery += 1

        for data in POSTS:
            values = {key: value for key, value in data.items() if key != 'slug'}
            values.update({
                'cover_image': '',
                'cover_video': None,
                'author_image': '',
                'author_name': 'Schnell Solutions',
                'author_role': 'Digital, technical and creative team',
                'is_published': True,
            })
            JournalPost.objects.update_or_create(slug=data['slug'], defaults=values)

        self.stdout.write(self.style.SUCCESS(
            f'Projects: {Project.objects.count()}. Journal articles: {JournalPost.objects.count()}. '
            f'Gallery items cleared of media: {cleared_gallery}.'
        ))
