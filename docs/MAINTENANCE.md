# Maintaining the profile

Run `python scripts/test_profile.py` and `python scripts/generate_profile.py` with Python 3.12. No packages or personal access tokens are required. The generator reads only GitHub's public profile API and public contribution calendar. All private project summaries are curated; the workflow never reads private repositories.

The checks include a network outage and unexpected calendar markup, using a temporary asset directory. Both cases must leave the last good SVG unchanged and create no partial output files. These failure checks use mocked responses, so they do not need network access.

GitHub Actions refreshes assets daily at 03:17 UTC and can be run manually. Enable Actions and allow the workflow's declared contents-write permission if repository policy blocks its commit. Public repository scheduled workflows may be disabled after 60 days of inactivity; re-enable the workflow if necessary. Failed requests or invalid calendar data fail before asset writes, preserving the previous graphics.

The public calendar reports contribution intensity levels and a total; it does not reveal private contribution content. Asteroid Sweep samples up to 18 active days across the year in a 22-second loop. The rocket follows a visible route, fires, and breaks sampled cells into fragments; cells reset on the next loop. Hit markers are animation targets, not commit counts. It is an animation, not a playable game. A reduced-motion picture source and a static-calendar link show the intact calendar.

Edit `README.md` for the skills prose, text stack and project table. The remaining header, stats and contribution graphics use a flat red/black terminal style; their layout and palette live in `scripts/generate_profile.py`. Generated assets are checked in so the profile works without a third-party image service. Private repositories remain private; summaries deliberately omit operational records, employee/customer information, source files, internal URLs and credentials.
