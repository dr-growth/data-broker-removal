# Dark Web / Breach Hygiene

Companion to the data-broker removal kit. Generic, shareable, no PII.

## The truth about "dark web removal"
You cannot delete your data from the dark web. Once a breach leaks it, it is copied
across criminal markets you can't reach. Any service selling "dark web removal" is lying.
The game is not removal -- it's making leaked data useless and blocking the fraud it enables.
Both are free.

## Step 1 -- See what's exposed
- Go to **haveibeenpwned.com**, enter each of your email addresses.
- It lists which breaches hit you and what leaked (passwords vs. just email).
- 7-ish breaches per email is normal. The count doesn't matter -- the leaked passwords do.

## Step 2 -- Lock your keystone email FIRST
Your primary email is the recovery address for everything else. Secure it and breaches can't cascade.
- Strong, unique password.
- Turn on 2FA (authenticator app or passkey, not SMS if avoidable).

## Step 3 -- Kill password reuse
- Get a password manager (Bitwarden is free; 1Password is paid).
- Change passwords on any breached account where you reused a password.
- Make every account's password unique going forward. Leaked passwords become dead.

## Step 4 -- Turn on 2FA on what matters
Email, bank, brokerage, anything financial. Even with your password, they can't get in.

## Step 5 -- Freeze your credit (highest-value move)
The #1 real risk from leaked data is someone opening accounts in your name.
- Freeze at all 3 bureaus: Equifax, Experian, TransUnion.
- Free, ~15 min, reversible when you need credit.

## Reading your breach results
Not every breach needs action. Triage by what leaked:
- **Password leaked + recent (esp. "credential stuffing" lists)** → highest priority. Assume that password is burned; change it everywhere you used it.
- **Password leaked but old + hashed (bcrypt)** → lower risk, still change it if reused.
- **Email-only breaches** → no action needed beyond awareness (expect more spam/phishing).

## What this does NOT do
Does not remove anything from the dark web (impossible). It defuses the data so the leak
can't be used against you. Re-check haveibeenpwned every few months; set up free breach
alerts (Google, your bank, or your password manager).
