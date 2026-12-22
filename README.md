# Schneller Solutions website

The public site for Schneller Solutions (Schneller Media and Technology), at schneller.solutions.
Django 5.2, server-rendered templates, Tailwind and Alpine from a CDN, SQLite.

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py update_services   # loads the value-led service copy
python manage.py runserver
```

Settings come from `.env` (see `SchnellSolutions/settings.py`): `SECRET_KEY`, `DEBUG`,
`ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `SITE_DOMAIN`, `USE_X_FORWARDED_PROTO`.
In production always set `SECRET_KEY` and `DEBUG=false`.

## Pages

| Page | Address | Source |
|---|---|---|
| Home | `/` | `templates/index.html` |
| Services | `/expertise/<service>/` | `Service` rows, copy in `core/management/commands/update_services.py` |
| Package landing pages | `/<group>/<package>/`, e.g. `/websites/business-site/` | `core/packages.py` + `templates/package_detail.html` |
| Work, Journal, About, Contact | `/work/`, `/journal/`, `/about/`, `/contact/` | database + templates |
| Sitemap, robots | `/sitemap.xml`, `/robots.txt` | `core/sitemaps.py`, `core/views.py` |

To add or retire a package, edit `core/packages.py` only. Prices are public "from" figures;
minimum fees never go in the code (a test checks this).

## Tests

```bash
python manage.py test
```

CI (`.github/workflows/ci.yml`) runs `check`, a missing-migrations check and the tests on every push.

## Deploying

After each deploy run `python manage.py migrate` and `python manage.py update_services`,
so the service copy in the database matches the code. See `docs/DECISIONS.md` for hosting.
