# CLAUDE.md

Instructions for Claude and other agents working in this repository.

- Business name: Schneller Solutions, also Schneller Media and Technology (legal name). Domain: schneller.solutions.
  Both live in `SchnellSolutions/settings.py` (`SITE_NAME`, `SITE_LEGAL_NAME`, `SITE_DOMAIN`); templates read them
  from the context processor. Never hard-code the name in templates.
- Copy rule: lead with the outcome the client gets ("Grow your online presence"), then the service as proof.
  Never lead with the task ("Let's build your website").
- Prices on the site are "From KES …" only. Minimum fees stay in the private pricing doc and never enter this repo.
- Packages live in `core/packages.py` (one data file, one template). Service copy lives in
  `core/management/commands/update_services.py`; changing a service name changes its slug and URL.
- Keep the existing structure: function views in `core/views.py`, templates in `templates/`, shared styles in
  `templates/includes/service_shared_styles.html`.
- Run `python manage.py test` before every commit. Add a test for new logic.
- Don't add dependencies for a few lines of code. Ask before any paid service.
- Project memory: read and update `docs/PROJECT_MEMORY.md`. Decisions and their reasons: `docs/DECISIONS.md`.
