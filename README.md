# Data Broker Removal -- DIY Kit

Free, reusable, shareable system to remove yourself from people-search and data-broker sites -- the ones that publish your name, address, and phone, and feed spam callers. No subscription. Run it once, re-run any time the spam creeps back.

Built for myself; designed to hand to anyone (partner, friends, family) who has the same problem.

## Why DIY instead of a paid service

Paid services (DeleteMe, Incogni, Optery) automate this for ~$100-250/yr. This kit does the same opt-outs by hand for $0. Trade-off: you spend ~3-4 hours per round and re-run every ~90 days, because brokers re-list you from public records. The kit makes each round fast by pre-filling everything.

## How it works

1. **Registry** (`brokers/registry.json`) -- the generic list of brokers, their opt-out URLs, what each needs, and how each verifies. No personal data. This is the shareable core.
2. **Profile** (`profiles/<you>.profile.md`) -- your personal info. Gitignored. Never committed, never shared.
3. **Generator** (`generate.py`) -- merges your profile + the registry into a personalized worksheet, ready-to-send emails, and a tracker.

## Run it for yourself

```bash
# 1. Copy the template and fill in your info
cp profiles/profile.template.md profiles/yourname.profile.md
$EDITOR profiles/yourname.profile.md

# 2. Generate your personalized files
python3 generate.py profiles/yourname.profile.md

# 3. Open output/yourname.worksheet.md and work top to bottom.
#    Send the emails in output/yourname.emails.md from your reply address.
#    Track progress in output/yourname.tracker.md.
```

No dependencies -- just Python 3. Outputs land in `output/` (gitignored, since they contain your data).

## The order that matters

1. **Phone hygiene first** (Do Not Call registry + phone settings) -- kills some calls same day.
2. **PeopleConnect cluster** -- one form removes 5 sites at once.
3. **Phone-keyed sites** (WhitePages, USPhoneBook, AnyWho) -- these are where spam callers scrape your number. Highest impact on calls.
4. **Everything else** by priority.
5. **Re-run in 90 days.** Brokers re-list. Mark REAPPEARED in your tracker and resubmit.

## Honest limits

- This covers the ~20 highest-impact people-search sites, not all 700+ brokers. That's the 80/20 for spam calls.
- Legal leverage: only California residents can cite CCPA or use the state's DROP one-stop deletion platform. Everyone else relies on each broker's own opt-out policy -- which still works, just without the legal hammer.
- A human (you) still clicks submit, solves captchas, and clicks email confirmations. No tool can fully automate that, paid or not.

## Privacy rules baked in

- Your filled profile and all generated output are gitignored. Only the template, registry, and generator are shareable.
- Removal emails never include your DOB -- you never volunteer a data point a broker may not already have.
- Use a real inbox you check as your reply address; some confirmations arrive there.

## Files

| Path | Shareable? | Purpose |
|------|-----------|---------|
| `brokers/registry.json` | yes | The broker list + methods |
| `templates/email-removal.md` | yes | Parameterized email template |
| `profiles/profile.template.md` | yes | Blank profile to copy |
| `generate.py` | yes | Merges profile + registry -> your files |
| `profiles/*.profile.md` | NO (gitignored) | Your PII |
| `output/*` | NO (gitignored) | Your generated worksheet/emails/tracker |
