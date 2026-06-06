<!--
Generic opt-out email template. No PII. Safe to share/commit.
generate.py fills the {{placeholders}} from a profile and emits ready-to-send text per email-method broker.
Privacy note: we deliberately DO NOT include DOB in emails. Never volunteer a data point the broker may not already have. Name + addresses + phone is enough to locate a listing.
-->

To: {{broker_email}}
From: {{reply_email}}
Subject: Personal Information Removal / Opt-Out Request - {{full_name}}

To whom it may concern,

I request the removal and suppression of all personal information associated with me from {{broker_name}} and any affiliated sites or databases you operate.

Information to locate my listing(s):
- Name: {{full_name}}{{name_variants_suffix}}
- Phone: {{phone}}
- Current address: {{current_address}}
- Prior addresses: {{prior_addresses}}
- Listing URL(s): [search {{broker_name}} for your name and paste the profile URL(s) here]

Please delete and suppress these records under your opt-out/suppression policy, do not re-list this information from public-record sources going forward, and confirm in writing once completed.

Thank you,
{{full_name}}
{{reply_email}}
