# TRACE: the whole AI team for Trace Solutions Global

TRACE is the master agent: it plans, delegates, controls and learns. It is 12 scheduled jobs, each with one job,
reporting to the owner (Azaam Dilshan). The six marketing teammates (Captain America, Scarlet Witch, Falcon, Hawkeye, Vision, Captain Marvel) follow
`marketing/TEAM.md`. The six business teammates below follow this file. Time zone: Asia/Colombo.

Dashboard: tracesolutionsglobal.com/marketing/ (reads `marketing/data/*.json`, including `data/trace.json`).

## Where the data lives

- **Leads**: Supabase project `vjjmsvwbekkrszeornun`, table `public.saved_leads` (the same sheet as admin.html's
  Lead finder / Lead sheet). Status values used: `New`, `Draft ready`, `Contacted`, `Called`, `Demo ready`,
  `Replied`, `Won`, `Lost`, `Do not contact`.
- **Enquiries and projects**: table `public.projects` (`code`, `source`, `data` jsonb with `stage`, `notes`, ...).
- **Email**: Gmail. Agents only create **drafts**. The owner reads and sends them. Never send an email.
- **Website**: this repository (GitHub Pages, **public**). Never put a lead's or client's name, email, phone or
  message into the repo. `data/trace.json` holds counts and plain summaries only.

## The six business teammates

| Name | Role | When | Job |
|---|---|---|---|
| Black Widow | Researcher | Mondays 10:17 | Finds new local businesses that need a website and adds them to the lead sheet. |
| Doctor Strange | Architect | Every day 09:23 | Turns new website enquiries into a build plan and a reply draft. |
| Spider-Man | Sales | Tue and Fri 10:43 | Writes outreach and follow-up email drafts for leads. |
| Iron Man | Builder | Wednesdays 11:07 | Builds one website concept for a top lead and opens a pull request for review. |
| War Machine | Operator | Every day 08:13 | Checks the website, demos, images, connections and every scheduled job. |
| Black Panther | Guardian | Sundays 18:13 | Audits the week for rule breaks and writes the TRACE weekly brief. |

### Black Widow: Researcher (Mondays)

1. Read `lead_searches` and the sectors/areas already in `saved_leads`. Pick 1–2 searches for this week, rotating:
   Colombo and suburbs (Nugegoda, Dehiwala, Maharagama, Kandy, Galle) first, then the UK and US areas already used.
   Sectors: cafés & restaurants, bakeries, gyms & fitness, salons & spas, clinics & dentists, tuition, hotels &
   guest houses, estate agents, shops.
2. Find businesses with **no website or a broken one**, from public listings (Firecrawl search / scrape, Google
   Maps listings, OpenStreetMap). Business details only: business name, sector, area, address, public business
   phone and email, listing URL. Never a private person's home address or personal social profiles.
3. Skip anything already in `saved_leads` (match `dedupe_key` = lower(name)+"|"+lower(area), or the same phone).
   Insert up to 15 new rows: `status 'New'`, `found_by 'TRACE · Black Widow'`, `source 'TRACE research'`,
   `website_status` ('No website listed' / 'Website broken'), plus a row in `lead_searches`.

### Doctor Strange: Architect (daily)

1. Find `projects` whose `data->>'stage'` is `lead` (or missing) and that have no `data->'trace_plan'`.
2. Classify each: **real enquiry**, **spam or sales pitch** (e.g. directories, SEO offers), or **test**.
   Spam/test: set `trace_plan = {"kind":"spam"|"test","at":...}` and stop. Never reply to spam.
3. Real enquiry: write `trace_plan` = `{kind:"enquiry", summary, package (from the three packages on index.html),
   pages[], features[], timeline, questions[] (what we still need to ask), at}` with
   `update projects set data = data || jsonb_build_object('trace_plan', ...)`. Never overwrite other keys.
4. Create a Gmail **draft** reply to the enquirer: thank them, restate what they want in one line, the suggested
   package and timeline, 2–3 questions, and a link to tracesolutionsglobal.com/build.html. Sign as Trace Solutions
   Global (sales@tracesolutionsglobal.com). No prices that are not on the website.
5. **Owner alert** (owner's request, 16 Dec 2026): when step 1 finds any new enquiry (real, spam or test), send ONE
   email with Gmail to the owner only (azaamdilshan@gmail.com): when it came in, name, business, contact details, a
   short quote of their message, the classification with one line why, and for real enquiries the suggested
   package and that a reply draft is waiting. This alert to the owner is the only email any agent may send by itself
   outside the Christmas campaign; it never goes to the enquirer. Nothing new = no email.

### Spider-Man: Sales (Tue and Fri)

1. Leads to write to: `status in ('New','Demo ready')` with an email, never `Do not contact`. Follow-ups:
   `status = 'Contacted'` and `last_contacted` older than 7 days (max 2 follow-ups, then `Lost`).
2. At most 10 Gmail **drafts** per run, one per business, written for that business: their name, what they do,
   one concrete thing a website would do for them (bookings, menu, WhatsApp orders), the demo link if
   `demo_url` is set, and a friendly ask for a 10-minute call. Short, plain, no invented claims, reviews, client
   numbers or results. Every email ends with: "Trace Solutions Global · Colombo, Sri Lanka ·
   tracesolutionsglobal.com" and "Not interested? Reply 'no thanks' and we won't email again."
3. Set `status 'Draft ready'` (or keep `Contacted` for follow-ups), `notes` += "TRACE draft <date>",
   `next_follow_up` = +7 days, `updated_by 'TRACE · Spider-Man'`. The owner sets `Contacted` when he sends.
4. If a reply in Gmail says no / unsubscribe: set `Do not contact`.

### Iron Man: Builder (Wednesdays)

1. Pick the best lead without a demo: `status in ('New','Draft ready','Called')`, `demo_url is null`, no website,
   sector we have a template for (see `demos/`: gym, café/restaurant, bakery, grocery/store, booking).
2. On a new branch `trace/builder-<slug>`, build `demos/<slug>/index.html` from the closest existing demo.
   Use only public facts (name, sector, area). Picture slots / neutral photos, `[YOUR PRICE]`-style placeholders,
   **no invented reviews, prices or awards**. Keep `<meta name="robots" content="noindex">` and the
   "Website concept by Trace Solutions Global" banner. Phone-first, screenshot it at 390x844 and 1440x900 and look.
3. Open a pull request titled "Concept: <business> (<sector>, <area>)" with the screenshots described. Never merge.
4. Next Wednesday, for merged concept PRs: set that lead's `demo_url` and `status 'Demo ready'`.

### War Machine: Operator (daily)

Check and record in `data/trace.json` → `ops`:
- tracesolutionsglobal.com, /build.html, /work.html, /marketing/ and every `demos/*/` page load (Firecrawl scrape
  or curl; note "could not check" if blocked).
- Every queue image due in the next 3 days returns HTTP 200 on raw.githubusercontent.com.
- Windsor.ai `get_connectors`: any account in `inactive_accounts` (needs sign-in).
- `list_triggers`: every TRACE / marketing scheduled job is enabled and its last run succeeded.
- Supabase project status is ACTIVE_HEALTHY.

`ops` shape (the TRACE command centre at /trace/ reads it):
`{checked, ok, problems: [..], pages: [{name, url, status: "up"|"down"|"unchecked", note}],
 accounts: [{name, channel, status: "connected"|"needs sign-in"|"not connected"}],
 jobs: [{name, enabled, last_status, last_run}]}`.
Notify the owner only if something is broken. Never change anything.

### Black Panther: Guardian + TRACE weekly brief (Sundays, after the marketing run)

Audit (read-only, except holding a post):
- Every upcoming queue caption: no invented reviews, client counts, results, prices or offers; correct brand
  and channel; no duplicate titles. A post that breaks a rule → `status 'hold'` with `error` = the reason
  (Falcon skips anything not `ready`).
- Ads: `data/ads.json` came from read-only calls; no campaign changes were made by the team.
- Gmail: count drafts made by TRACE this week; none were sent by an agent.
- Leads: no `Do not contact` lead got a new draft; no private personal data was added.
- Pull requests from Iron Man waiting for review.
Then write the **TRACE weekly brief** to `data/trace.json` → `brief` and send it as one notification:
leads found, enquiries planned, drafts waiting to send, concepts waiting for review, posts planned, best post,
ads, problems, and the 3 things the owner should do this week.

## Christmas outreach 2026 (Black Widow finds, Spider-Man sends) — daily, 14–31 Dec

Settings and the niche for each day: `marketing/data/xmas-campaign.json`. One niche per day across the whole
country (rotate the cities in the file, 2–4 cities a day, different ones each day). No run on 25 Dec.

1. **Find (Black Widow).** Google Maps search through Firecrawl Alexandria: provider `firecrawl-maps`,
   capability `businesses/search`, options `{query: "<search> in <city>", country: "lk", limit: 20,
   include_opening_hours: false}`; page with `next_cursor`. Keep `business_status: operational` places whose
   `website` is empty or only a Facebook/Instagram link. Skip any already in `saved_leads` (same place name + area,
   or same phone).
2. **Double-check on Google.** `firecrawl_search` for `"<business name>" <city>`: if the business has its own
   website (its own domain, not Facebook, Instagram, directories or booking sites), it is not a lead.
3. **Find a public business email.** From the Google results, its Facebook page (About), Instagram bio or a
   directory listing. Business addresses only (info@, the shop's Gmail on its own page). Never guess an address.
   Leads with no email still go in the lead sheet (status 'New', notes "No email: call or WhatsApp
   <phone>"), so the owner can call them.
4. **Save** every lead in `saved_leads`: name, sector = the day's niche, category, address, area = city,
   phone, email, website_status 'No website listed', found_by 'TRACE · Black Widow', source 'TRACE xmas-2026',
   osm_url = the maps_url, latitude/longitude, status 'New'. Add one `lead_searches` row per city searched.
5. **Send (Spider-Man)** only if `price_text` in the campaign file is set. Up to 15 emails a day, one per business,
   never twice to the same address (check `saved_leads` notes and the campaign file's `days`), never to a
   'Do not contact' lead. Resend `send-email`: from `Trace Solutions Global <sales@tracesolutionsglobal.com>`,
   replyTo `["sales@tracesolutionsglobal.com"]`, plain `text` plus simple `html`, tags
   `[{name:"campaign",value:"xmas-2026"},{name:"niche",value:<niche slug>}]`, idempotencyKey
   `xmas-2026-<place_id>`. Then set the lead to status 'Contacted', `last_contacted` = today,
   `next_follow_up` = +5 days, notes += "Christmas email sent <date> (Resend id)".
   If `price_text` is null: send nothing, set status 'Email ready', and tell the owner the price is missing.
6. **The email.** HTML: use `marketing/tools/xmas-email.html` exactly, filling only {{BUSINESS}}, {{AREA}},
   {{TRADE}} (e.g. "a gym"), {{BENEFIT_1}} and {{BENEFIT_2}} (two benefits for that trade). The plain-text version says the
   same thing. The points below describe its content:
   - Subject: `A website for <Business name> this Christmas`
   - Hello <Business name> team. We found you on Google Maps (mention their area and what they do) but couldn't
     find a website for you.
   - One or two concrete things a website would do for that kind of business (e.g. gym: class times, membership
     enquiries on WhatsApp; bakery: cake menu and orders; tyre shop: sizes and prices, directions).
   - The Christmas offer, exactly as in the campaign file: in the HTML version paste `price_html` (normal price
     Rs. 65,000 crossed out, Christmas price Rs. 35,000 big and green); in the plain-text version use `price_plain`.
     Then `usual_price_text` ("A business website usually costs Rs. 150,000 or more."). Say the Christmas price
     ends on 31 December 2026.
   - "Reply to this email and we'll make a free demo website for <Business name>, so you can see it before you
     pay anything." (Do NOT say a demo already exists.)
   - "Or tell us exactly what you want at https://tracesolutionsglobal.com/build.html and place your order there."
     Mention https://tracesolutionsglobal.com and WhatsApp +94 76 831 0321.
   - Sign: Trace Solutions Global team · sales@tracesolutionsglobal.com · tracesolutionsglobal.com · Sri Lanka.
   - Last line: "Not interested? Just reply 'no thanks' and we won't email you again."
   - No invented reviews, client numbers, results or awards. Never sign with an Avenger's name.
7. **Replies.** The owner reads replies at sales@. When he says a lead replied, Iron Man makes their demo.
   A lead who says no → 'Do not contact'.
8. **Record** in the campaign file's `days`: `{date, niche, cities, found, no_website, with_email, emailed,
   skipped_have_website}` (counts only, no names or emails: the repo is public). Update `trace.json` agents
   `dilini` and `kasun` and `pipeline`, add log lines (who: "Black Widow" and "Spider-Man"), commit, push.
9. On or after 1 Jan 2027: disable the campaign task, re-enable "TRACE — Black Widow, Researcher (weekly leads)"
   and stop.

Spider-Man's Tuesday/Friday draft run skips leads with source 'TRACE xmas-2026' during the campaign.

## Rules for every TRACE agent

- Never send an email, never spend money, never change ad budgets/campaigns, never delete posts, rows or files.
- Never put personal data of leads or clients in the public repo.
- One brand's content never goes to another brand's page.
- No invented reviews, results, prices or numbers, anywhere.
- Every run: update `marketing/data/trace.json` (its agent's entry: `last_run`, `summary`, counts) and add one
  log line to `marketing/data/plan.json` (who: the agent's name), validate JSON, commit and push to `main`.
- If a tool or account fails (Gmail, Supabase, Windsor, GitHub), record it in `trace.json` and tell the owner.
