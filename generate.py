#!/usr/bin/env python3
"""
Data Broker Removal -- worksheet generator.

Merges a profile (your PII) + brokers/registry.json + templates/email-removal.md
into three personalized files under output/:
  <name>.worksheet.md  -- click-through guide, your data pre-filled
  <name>.emails.md     -- ready-to-send email text for email-based brokers
  <name>.tracker.md    -- status table to mark progress / re-runs

No dependencies. Run:  python3 generate.py profiles/david.profile.md
Re-run any time spam creeps back. Outputs are gitignored (contain PII).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def parse_profile(path: Path) -> dict:
    text = path.read_text()
    m = re.search(r"```(.*?)```", text, re.S)
    block = m.group(1) if m else text
    data = {}
    for line in block.splitlines():
        if ":" in line and not line.strip().startswith("#"):
            k, _, v = line.partition(":")
            data[k.strip()] = v.strip()
    multi = ("name_variants", "prior_addresses", "emails")
    for k in multi:
        data[k] = [x.strip() for x in data.get(k, "").split(";") if x.strip()]
    return data


def state_of(addr: str) -> str:
    m = re.search(r",\s*([A-Z]{2})\s*\d{5}", addr or "")
    return m.group(1) if m else ""


def render_fields(fields, p) -> str:
    """Turn a broker's required-field list into a 'what to enter' instruction."""
    parts = []
    for f in fields:
        if f == "name":
            parts.append(f"name `{p['full_name']}`")
        elif f == "profile_url":
            parts.append("the **profile URL** you find by searching yourself")
        elif f == "email":
            parts.append(f"email `{p['reply_email']}`")
        elif f == "phone":
            parts.append(f"phone `{p['phone']}`")
        elif f == "address":
            parts.append(f"address `{p['current_address']}`")
        elif f == "addresses":
            addrs = "`, `".join([p["current_address"]] + p["prior_addresses"])
            parts.append(f"addresses `{addrs}`")
        elif f == "dob":
            parts.append(f"DOB `{p['dob']}`")
        elif f == "state":
            parts.append(f"state `{state_of(p['current_address'])}`")
        else:
            parts.append(f)
    return "; ".join(parts)


def variants_suffix(p) -> str:
    extra = [v for v in p["name_variants"] if v != p["full_name"]]
    return f" (also listed as {', '.join(extra)})" if extra else ""


def main():
    profile_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "profiles/david.profile.md"
    p = parse_profile(profile_path)
    reg = json.loads((ROOT / "brokers/registry.json").read_text())
    tmpl = (ROOT / "templates/email-removal.md").read_text()
    name_slug = re.sub(r"[^a-z0-9]+", "-", p["full_name"].lower()).strip("-")
    out = ROOT / "output"
    out.mkdir(exist_ok=True)

    is_ca = p.get("state_resident", "").upper() == "CA"
    brokers = sorted(reg["brokers"], key=lambda b: b.get("priority", 9))

    # ---- worksheet ----
    w = [f"# Data Broker Removal -- Worksheet for {p['full_name']}",
         "",
         "Work top to bottom. Check boxes as you go. Re-run `generate.py` any time to regenerate.",
         "",
         "## Your data (paste from here)",
         f"- Names: {', '.join('`'+v+'`' for v in p['name_variants'])}",
         f"- Phone: `{p['phone']}`",
         f"- DOB (only if a form forces it): `{p['dob']}`",
         f"- Current: `{p['current_address']}`",
         f"- Prior: {', '.join('`'+a+'`' for a in p['prior_addresses'])}",
         f"- Reply email: `{p['reply_email']}`",
         ""]

    if not is_ca:
        w += [f"> You are a **{p.get('state_resident','non-CA')}** resident, not California. "
              "No CCPA claim and no access to California's DROP platform. "
              "People-search sites honor opt-outs via their own policy anyway.", ""]

    w += ["## Batch 0 -- Phone hygiene (do FIRST, ~15 min)"]
    for s in reg["phone_hygiene"]:
        url = f" -- {s['url']}" if s["url"] else ""
        w.append(f"- [ ] {s['step']}{url}")
    w.append("")

    cl = reg["clusters"]["peopleconnect"]
    w += [f"## Batch 1 -- {cl['label']} (ONE form kills {len(cl['covers'])} sites)",
          f"- [ ] {cl['url']} -- create suppression account with `{p['reply_email']}`. "
          f"Covers **{', '.join(cl['covers'])}**. Enter name + DOB. {cl['note'].split('.')[-2].strip()}.",
          ""]

    w += ["## Batch 2 -- Individual brokers (by priority)", ""]
    for b in brokers:
        if b["method"] == "cluster":
            continue
        tag = {"email": "EMAIL", "form-or-email": "FORM or EMAIL", "phone": "PHONE-keyed",
               "form": "form"}.get(b["method"], b["method"])
        w += [f"### [ ] {b['name']}  ({tag}, ~{b['time']})",
              f"- URL: {b['url']}",
              f"- Enter: {render_fields(b['fields'], p)}",
              f"- Verify: {b['verify']}"]
        if b["method"] in ("email", "form-or-email"):
            w.append(f"- Email option: see `{name_slug}.emails.md` for ready-to-send text")
        if b.get("notes"):
            w.append(f"- Note: {b['notes']}")
        w.append("")

    esc = reg["escalation"]
    w += ["## If a broker ignores a valid request",
          f"- File with the FTC: {esc['ftc']}", f"- {esc['note']}", ""]
    (out / f"{name_slug}.worksheet.md").write_text("\n".join(w))

    # ---- emails ----
    e = [f"# Ready-to-send opt-out emails for {p['full_name']}",
         "",
         f"Send each from `{p['reply_email']}`. Paste the listing URL where marked. "
         "DOB is intentionally omitted -- never volunteer it.", ""]
    email_brokers = [b for b in brokers if b.get("email") and b["method"] in ("email", "form-or-email")]
    for b in email_brokers:
        body = (tmpl.split("-->", 1)[1] if "-->" in tmpl else tmpl)
        body = (body
                .replace("{{broker_email}}", b["email"])
                .replace("{{broker_name}}", b["name"])
                .replace("{{reply_email}}", p["reply_email"])
                .replace("{{full_name}}", p["full_name"])
                .replace("{{name_variants_suffix}}", variants_suffix(p))
                .replace("{{phone}}", p["phone"])
                .replace("{{current_address}}", p["current_address"])
                .replace("{{prior_addresses}}", "; ".join(p["prior_addresses"])))
        extra = "  (Also explicitly request removal of the **Reputation Score**.)" if b["name"] == "MyLife" else ""
        e += [f"## {b['name']} -> {b['email']}{extra}", "```", body.strip(), "```", ""]
    (out / f"{name_slug}.emails.md").write_text("\n".join(e))

    # ---- tracker ----
    t = [f"# Opt-Out Tracker -- {p['full_name']}",
         "",
         "Status: TODO / SUBMITTED / CONFIRMED / VERIFIED / FAILED / REAPPEARED",
         "",
         "| Broker | Method | Submitted | Status | Recheck (90d) | Notes |",
         "|--------|--------|-----------|--------|---------------|-------|"]
    seen = set()
    for b in brokers:
        label = b["name"] if b["method"] != "cluster" else f"{b['name']} (via PeopleConnect)"
        if b["name"] in seen:
            continue
        seen.add(b["name"])
        t.append(f"| {label} | {b['method']} | | TODO | | |")
    t += ["", "Re-run `generate.py` to refresh this list. Mark REAPPEARED + re-submit when data comes back."]
    (out / f"{name_slug}.tracker.md").write_text("\n".join(t))

    print(f"Generated for {p['full_name']}:")
    for suffix in ("worksheet", "emails", "tracker"):
        print(f"  output/{name_slug}.{suffix}.md")


if __name__ == "__main__":
    main()
