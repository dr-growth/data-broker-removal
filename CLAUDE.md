---
layer: memory
type: project
status: active
last_reviewed: 2026-06-05
domain: tools
---

# Data Broker Removal

Free, reusable, shareable DIY kit to scrub yourself from people-search / data-broker sites and stop the spam calls they feed. No paid service. Run, re-run, and hand to others. See `README.md` for the full how-to.

## Agent operating instructions

When loaded in a session:
1. Read `README.md` for the model: registry (generic) + profile (PII) + generator.
2. To run for a person: ensure `profiles/<name>.profile.md` exists (copy `profile.template.md`), then `python3 generate.py profiles/<name>.profile.md`. Outputs land in `output/` (gitignored).
3. Status of opt-outs lives in `output/<name>.tracker.md`, not here.
4. Never advance someone's opt-outs for them silently -- the human clicks submit, solves captchas, confirms emails. The kit only generates and tracks.

## Hard rules (do not violate)

- PII NEVER gets committed. `profiles/*.profile.md` and everything in `output/`, `logs/`, `config/` are gitignored. Verify with `git check-ignore <path>` before any commit. Only the registry, template, generator, and README are shareable.
- Removal emails NEVER include DOB. Name + addresses + phone is enough to locate a listing. Volunteering DOB hands the broker a field they may not have.
- Only California residents may cite CCPA or use the DROP platform. For everyone else, requests cite the broker's own opt-out policy. Do not assert a legal basis the person doesn't have (`state_resident` in the profile controls this).
- Never click confirmation links from unsolicited "removal" emails. Navigate to the broker site directly. Watch for lookalike domains (sp0keo.com).

## How it works (the 80/20)

Spam callers scrape phone numbers from people-search sites. Killing the ~20 highest-impact sites (phone-keyed ones first: WhitePages, USPhoneBook, AnyWho) drops the calls hard. This is not full coverage of 700+ brokers -- it is the subset that drives calls. Brokers re-list from public records, so re-run every ~90 days.

## Files

| Path | Shareable? | Purpose |
|------|-----------|---------|
| `README.md` | yes | Full how-to-run guide |
| `brokers/registry.json` | yes | Broker list + opt-out methods (the core asset) |
| `templates/email-removal.md` | yes | Parameterized removal email |
| `profiles/profile.template.md` | yes | Blank profile to copy |
| `generate.py` | yes | Merges profile + registry -> worksheet/emails/tracker |
| `profiles/*.profile.md` | NO | A person's PII (gitignored) |
| `output/*` | NO | Generated personalized files (gitignored) |

## Self-maintenance

- Update `brokers/registry.json` `version` + entries when a broker changes its opt-out URL/method (verify URLs each run -- brokers move pages).
- Update `last_reviewed` on any session that touches this project.
- When a new broker is added to the registry, no other file needs changing -- the generator picks it up.
