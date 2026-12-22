"""Package landing pages: one data file, one template (see docs/DECISIONS.md).

Add, edit or retire a package here; no new code or migration is needed.
Prices are public "from" figures only. Minimum fees never go in this file.
An empty price shows "Quoted per project".
"""

# Each group is one landing-page family, addressed as /<group>/<package>/.
# service_slug links the group to a Service row (see update_services.py).
GROUPS = {
    'social-media': {
        'name': 'Social media',
        'service_slug': 'online-business-development-growth',
        'headline': 'Grow your audience and reach new customers',
        'promise': 'Show up every day, grow every month, and turn followers into paying customers.',
        'who': [
            'Businesses that post when they remember, and want a steady presence instead.',
            'Hotels, restaurants and shops that sell on Instagram, TikTok and Facebook.',
            'Owners who want enquiries from social media, not only likes.',
        ],
    },
    'ads': {
        'name': 'Paid ads',
        'service_slug': 'online-business-development-growth',
        'headline': 'Turn ad spend into calls and sales',
        'promise': 'Every shilling tracked back to the enquiries it brought in.',
        'who': [
            'Businesses running ads without knowing what they return.',
            'Launches and offers that need customers quickly.',
            'Teams who want one monthly report in plain numbers.',
        ],
    },
    'seo': {
        'name': 'Search',
        'service_slug': 'online-business-development-growth',
        'headline': 'Be the business people find first',
        'promise': 'When customers search for what you sell, they find you, not your competitor.',
        'who': [
            'Local businesses that customers search for on Google Maps.',
            'Companies whose website gets few visitors from search.',
            'Owners who want enquiries that keep coming without paying per click.',
        ],
    },
    'websites': {
        'name': 'Websites',
        'service_slug': 'software-web-development',
        'headline': 'Grow your online presence and win customers',
        'promise': 'A website that brings you enquiries, not just visitors.',
        'who': [
            'Businesses with no website, or one that brings in no work.',
            'Brands that need customers to trust them in the first few seconds.',
            'Teams that want bookings, sales or WhatsApp chats straight from the site.',
        ],
    },
    'apps': {
        'name': 'Apps',
        'service_slug': 'software-web-development',
        'headline': 'Put your business in your customers’ pockets',
        'promise': 'Turn your best idea into an app people use every day.',
        'who': [
            'Founders who want to test an idea with real users.',
            'Businesses whose customers order, book or pay again and again.',
            'Teams replacing spreadsheets and paper with one system.',
        ],
    },
    'branding': {
        'name': 'Branding',
        'service_slug': 'creative-design-media-printing',
        'headline': 'Look like the leader in your market',
        'promise': 'A brand customers remember and trust at first sight.',
        'who': [
            'New businesses that need a name to look established from day one.',
            'Businesses whose look no longer matches the quality they deliver.',
            'Teams who want every post, page and print to look the same.',
        ],
    },
    'filming': {
        'name': 'Filming',
        'service_slug': 'creative-design-media-printing',
        'headline': 'Tell your story on camera',
        'promise': 'Video that makes people stop scrolling and start buying.',
        'who': [
            'Hotels, venues and events that sell an experience.',
            'Brands launching a product, offer or new location.',
            'Businesses that need a steady flow of reels for social media.',
        ],
    },
    'photography': {
        'name': 'Photography',
        'service_slug': 'creative-design-media-printing',
        'headline': 'Show your business at its best',
        'promise': 'Photos that make customers want to visit, book or buy.',
        'who': [
            'Hotels, restaurants and shops showing rooms, food or products.',
            'Teams who need professional portraits for the website and LinkedIn.',
            'Businesses refreshing tired photos on their site and listings.',
        ],
    },
    'networks': {
        'name': 'Networks',
        'service_slug': 'networking-security-it-infrastructure',
        'headline': 'Stay connected, always',
        'promise': 'Fast, reliable internet that keeps your team working, not waiting.',
        'who': [
            'Offices where the Wi-Fi drops in some rooms.',
            'Businesses moving into a new office or floor.',
            'Teams that lose time to slow or unreliable connections.',
        ],
    },
    'it-support': {
        'name': 'IT support',
        'service_slug': 'networking-security-it-infrastructure',
        'headline': 'Keep your team working while we handle IT',
        'promise': 'Problems fixed fast, and most of them fixed before anyone notices.',
        'who': [
            'Offices with no IT person of their own.',
            'Teams that wait days for someone to fix a laptop or printer.',
            'Businesses that need backups and accounts managed properly.',
        ],
    },
    'security': {
        'name': 'Security and CCTV',
        'service_slug': 'networking-security-it-infrastructure',
        'headline': 'Protect what you’ve built',
        'promise': 'Know your home, shop or office is safe, day and night.',
        'who': [
            'Homes that want to see who is at the gate from a phone.',
            'Shops and offices protecting stock, cash and staff.',
            'Premises that need cameras covering every entrance and yard.',
        ],
    },
}

# Prices come from the public website copy doc. Leave '' where only the
# private pricing doc has a figure.
PACKAGES = [
    # Social media
    {'group': 'social-media', 'slug': 'starter', 'name': 'Starter', 'price': 'From KES 35,000 a month',
     'summary': 'A steady, professional presence on your main channels.',
     'includes': ['A monthly content plan built on what your customers care about', 'Designed posts and reels',
                  'Replies to comments and messages', 'A monthly report on followers, reach and enquiries']},
    {'group': 'social-media', 'slug': 'growth', 'name': 'Growth', 'price': 'From KES 75,000 a month',
     'summary': 'More content, more channels and targeted ads to grow faster.',
     'includes': ['Everything in Starter', 'More posts and reels each month', 'Targeted ads to reach new customers',
                  'A monthly review call to plan the next month']},
    {'group': 'social-media', 'slug': 'scale', 'name': 'Scale', 'price': 'From KES 150,000 a month',
     'summary': 'A full content team for brands with several locations or audiences.',
     'includes': ['Everything in Growth', 'Content shoots on location', 'Campaigns for launches and seasons',
                  'Reporting by channel and location']},
    # Paid ads
    {'group': 'ads', 'slug': 'management', 'name': 'Ads management', 'price': '',
     'summary': 'Google, Meta and TikTok ads set up, run and improved every week.',
     'includes': ['Campaign plan and audience targeting', 'Ad copy and designs', 'Call and enquiry tracking',
                  'Weekly improvements and a monthly results report']},
    # Search
    {'group': 'seo', 'slug': 'local', 'name': 'Local search', 'price': 'From KES 25,000 a month',
     'summary': 'Show up on Google Maps and local searches near you.',
     'includes': ['A complete Google Business Profile', 'Local listings checked and corrected',
                  'A plan to collect real customer reviews', 'A monthly report on calls, directions and visits']},
    {'group': 'seo', 'slug': 'growth', 'name': 'Search growth', 'price': '',
     'summary': 'Rank for the searches your customers make, across Kenya and beyond.',
     'includes': ['Keyword research based on what customers search', 'Website fixes that help Google read your pages',
                  'Useful articles and landing pages', 'A monthly ranking and enquiry report']},
    # Websites
    {'group': 'websites', 'slug': 'launch-page', 'name': 'Launch page', 'price': 'From KES 35,000',
     'summary': 'One fast page that explains what you do and gets people in touch.',
     'includes': ['A mobile-first page with clear copy', 'WhatsApp and enquiry buttons',
                  'Google set up so customers can find you', '30 days of free fixes after launch']},
    {'group': 'websites', 'slug': 'business-site', 'name': 'Business site', 'price': 'From KES 90,000',
     'summary': 'A full website built around one goal: more calls, bookings or sales.',
     'includes': ['Pages for each service, about and contact', 'A design that builds trust in seconds',
                  'Enquiry forms, WhatsApp and M-Pesa where you need them', 'Search setup and 30 days of free fixes']},
    {'group': 'websites', 'slug': 'online-shop', 'name': 'Online shop or bookings', 'price': '',
     'summary': 'Sell products or take bookings online, with payments built in.',
     'includes': ['Product or booking pages', 'M-Pesa and card payments', 'Order or booking emails and alerts',
                  'Training so your team can run it']},
    {'group': 'websites', 'slug': 'custom-web-app', 'name': 'Custom web app', 'price': '',
     'summary': 'A web system shaped around how your business works.',
     'includes': ['Planning sessions to map your process', 'Accounts, dashboards and reports',
                  'Connections to the tools you already use', 'Testing before launch']},
    {'group': 'websites', 'slug': 'care-plan', 'name': 'Website care plan', 'price': '',
     'summary': 'Your site kept fast, safe and up to date every month.',
     'includes': ['Hosting checks and backups', 'Security and software updates', 'Small content changes',
                  'A monthly health report']},
    # Apps
    {'group': 'apps', 'slug': 'first-version', 'name': 'First version', 'price': 'From KES 450,000',
     'summary': 'A first app you can put in front of real users and learn from.',
     'includes': ['The core features your users need first', 'iOS, Android or web', 'Store submission',
                  'A plan for the next version']},
    {'group': 'apps', 'slug': 'full-app', 'name': 'Full app', 'price': '',
     'summary': 'A complete app with accounts, payments and notifications.',
     'includes': ['User accounts and profiles', 'M-Pesa and card payments', 'Notifications',
                  'An admin dashboard for your team']},
    {'group': 'apps', 'slug': 'platform', 'name': 'Platform', 'price': '',
     'summary': 'A multi-user platform that runs a whole part of your business.',
     'includes': ['Apps for customers, staff and admins', 'Integrations with your other systems',
                  'Reporting and analytics', 'Launch support']},
    {'group': 'apps', 'slug': 'care-plan', 'name': 'App care plan', 'price': '',
     'summary': 'Your app kept running, updated and improved after launch.',
     'includes': ['Monitoring and bug fixes', 'Updates for new phone software', 'Small improvements each month',
                  'A monthly health report']},
    # Branding
    {'group': 'branding', 'slug': 'starter', 'name': 'Brand starter', 'price': 'From KES 60,000',
     'summary': 'The essentials to look professional from day one.',
     'includes': ['Logo and colours', 'Fonts and a short brand guide', 'Social media profile designs',
                  'Business card design']},
    {'group': 'branding', 'slug': 'full-identity', 'name': 'Full identity', 'price': '',
     'summary': 'A complete brand system used the same way everywhere.',
     'includes': ['Everything in Brand starter', 'A full brand guide', 'Social media templates',
                  'Printed materials and signage designs']},
    # Filming
    {'group': 'filming', 'slug': 'social-video', 'name': 'Social video', 'price': 'From KES 60,000',
     'summary': 'Short reels made for Instagram, TikTok and WhatsApp.',
     'includes': ['A short plan and shot list', 'A half-day shoot', 'Edited reels sized for each channel',
                  'Captions and music']},
    {'group': 'filming', 'slug': 'brand-video', 'name': 'Brand video', 'price': '',
     'summary': 'A polished video that explains who you are and why people choose you.',
     'includes': ['Concept and script', 'A full-day shoot', 'Edit, colour and sound',
                  'Cut-downs for social media']},
    {'group': 'filming', 'slug': 'brand-film', 'name': 'Brand film', 'price': '',
     'summary': 'A cinematic film for launches, campaigns and big moments.',
     'includes': ['Creative concept and storyboard', 'A multi-day shoot', 'Full post-production',
                  'Versions for web, social and events']},
    # Photography
    {'group': 'photography', 'slug': 'photo-day', 'name': 'Photo day', 'price': '',
     'summary': 'A day of photos of your space, food, products or team.',
     'includes': ['A shot list agreed before the day', 'A full-day shoot', 'Edited, colour-corrected photos',
                  'Files sized for web, social and print']},
    # Networks
    {'group': 'networks', 'slug': 'small-office', 'name': 'Small office', 'price': 'From KES 120,000',
     'summary': 'Reliable wired and Wi-Fi coverage for a small office.',
     'includes': ['A site survey', 'Structured cabling and network points', 'Office-wide Wi-Fi',
                  'Testing and a network map']},
    {'group': 'networks', 'slug': 'medium-office', 'name': 'Medium office', 'price': '',
     'summary': 'A network built for a bigger team, several rooms or floors.',
     'includes': ['A site survey and design', 'Cabling, switches and Wi-Fi across the office',
                  'Separate guest Wi-Fi', 'Testing and a network map']},
    {'group': 'networks', 'slug': 'extra-points', 'name': 'Extra points', 'price': '',
     'summary': 'New network points added to an office you already run.',
     'includes': ['Points where you need them', 'Neat, labelled cabling', 'Testing of every point',
                  'An updated network map']},
    {'group': 'networks', 'slug': 'maintenance', 'name': 'Network maintenance', 'price': '',
     'summary': 'Regular checks that keep your network fast and safe.',
     'includes': ['Scheduled check visits', 'Updates for routers and switches', 'Fixes for slow spots',
                  'A short report after each visit']},
    # IT support
    {'group': 'it-support', 'slug': 'managed', 'name': 'Managed support', 'price': 'From KES 6,000 per user a month',
     'summary': 'One team looking after your computers, accounts and backups.',
     'includes': ['Help by phone, WhatsApp and remote access', 'Accounts and email managed',
                  'Backups checked', 'A monthly report on issues fixed']},
    # Security
    {'group': 'security', 'slug': 'home', 'name': 'Home', 'price': 'From KES 55,000 installed',
     'summary': '4 cameras covering your gate, doors and compound.',
     'includes': ['4 HD cameras with night vision', 'Live viewing on your phone', 'Alerts on your phone, day and night',
                  'A 1-year workmanship warranty']},
    {'group': 'security', 'slug': 'business', 'name': 'Business', 'price': 'From KES 95,000 installed',
     'summary': '8 cameras for a shop or office, inside and out.',
     'includes': ['8 HD cameras with night vision', 'Live viewing on your phone', 'Recordings kept safe',
                  'A 1-year workmanship warranty']},
    {'group': 'security', 'slug': 'premises', 'name': 'Premises', 'price': 'From KES 185,000 installed',
     'summary': '16 cameras for warehouses, yards and large sites.',
     'includes': ['16 HD cameras with night vision', 'Live viewing on your phone', 'Recordings kept safe',
                  'A 1-year workmanship warranty']},
    {'group': 'security', 'slug': 'night-ai-upgrade', 'name': 'Night and AI upgrade', 'price': '',
     'summary': 'Smarter cameras that spot people and vehicles, even at night.',
     'includes': ['Colour night-vision cameras', 'Person and vehicle detection', 'Fewer false alerts',
                  'Setup on your existing system where possible']},
    {'group': 'security', 'slug': 'home-monitoring', 'name': 'Home monitoring', 'price': 'From KES 5,000 a month',
     'summary': 'Regular checks so your home system works when you need it.',
     'includes': ['System health checks', 'Alerts on your phone, day and night', 'Recording checks',
                  'Priority repair visits']},
    {'group': 'security', 'slug': 'business-monitoring', 'name': 'Business monitoring', 'price': '',
     'summary': 'Regular checks and support for business camera systems.',
     'includes': ['System health checks', 'Alerts on your phone, day and night', 'Recording checks',
                  'Priority repair visits']},
]

STEPS = [
    ('Free call', 'Tell us the result you need. We listen, ask questions and suggest the right package.'),
    ('Proposal', 'You get a clear scope, timeline and price in writing before any work starts.'),
    ('Delivery', 'We do the work on the agreed dates and keep you updated.'),
    ('Results report', 'We show you what changed: enquiries, reach, uptime or sales.'),
]

_BY_KEY = {(p['group'], p['slug']): p for p in PACKAGES}


def _with_group(package):
    return {**GROUPS[package['group']], **package, 'group_name': GROUPS[package['group']]['name']}


def get_package(group, slug):
    package = _BY_KEY.get((group, slug))
    return _with_group(package) if package else None


def all_packages():
    return [_with_group(p) for p in PACKAGES]


def packages_for_service(service_slug):
    return [p for p in all_packages() if p['service_slug'] == service_slug]


def related_packages(package, limit=2):
    others = [p for p in all_packages() if p['service_slug'] == package['service_slug']
              and (p['group'], p['slug']) != (package['group'], package['slug'])]
    same_group = [p for p in others if p['group'] == package['group']]
    return (same_group + [p for p in others if p not in same_group])[:limit]


def package_faqs(package):
    price = package['price'] or 'We quote each project after a free call'
    return [
        {'question': f'How much does {package["name"]} cost?',
         'answer': f'{price}. Every package is tailored, so book a free call for an exact quote.'},
        {'question': 'How long does it take?',
         'answer': 'We agree a timeline in the proposal before work starts, and we keep to it.'},
        {'question': 'Can I combine this with other services?',
         'answer': 'Yes. Schneller Solutions handles websites, content, networks and security as one team, '
                   'so nothing falls between suppliers.'},
        {'question': 'How do we get started?',
         'answer': 'Book a free call. We listen to what you need and send a written proposal.'},
    ]
