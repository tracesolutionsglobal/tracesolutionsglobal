# Trace marketing team runbook

This folder runs the automated marketing team for three brands. The dashboard is `marketing/index.html`
(admin tab "Marketing team" on tracesolutionsglobal.com/admin.html). It reads `marketing/data/*.json`.

Repository: https://github.com/tracesolutionsglobal/tracesolutionsglobal, branch `main` (GitHub Pages serves it).
Image URLs: `plan.image_base` + `queue[].image`, i.e.
`https://raw.githubusercontent.com/tracesolutionsglobal/tracesolutionsglobal/main/marketing/assets/<image>`.
Time zone: Asia/Colombo for every date and time.

## The team

| Name | Role | Job |
|---|---|---|
| Captain America | Marketing Lead | Sunday planning: keep every posting day for the next 14 days filled with one post per active brand. Writes the weekly log line. |
| Scarlet Witch | Content Creator | Makes images + captions for queue items with `status: "needs_image"`. |
| Falcon | Publisher | Daily: posts today's `ready` items to each active channel, once. |
| Hawkeye | Ads Analyst | Sunday: reads Meta ads results (read-only) and writes `data/ads.json`. Never changes campaigns, budgets or bids. |
| Vision | Insights | Sunday: reads page/account insights and writes `data/insights.json`. |
| Captain Marvel | Video Presenter | The owner's HeyGen avatar. Videos are added by the owner; Falcon posts them as Reels when a queue item has `video`. |

The six business teammates (Black Widow, Doctor Strange, Spider-Man, Iron Man, War Machine, Black Panther) and TRACE, the master agent, are in
`marketing/TRACE.md`.

## Posting rhythm

`plan.cycle`: anchor 2026-12-14, pattern post, post, rest (repeats every 3 days).
Day n = (date − anchor) in days; `pattern[n mod 3]`. On a `rest` day nobody posts.
One post per brand per posting day, about 7 PM Colombo time. A brand posts only on or after its `start` date.

## Brands and channels (Windsor.ai for Social Media connector)

| Brand id | Name | Facebook (`facebook_organic`) | Instagram (`instagram`) |
|---|---|---|---|
| tsg | Trace Solutions Global | 1443664422160330 | 17841466676522127 (only if active in get_connectors) |
| tsc | Trace Street Clothing | 549538418231809 | not connected |
| ba | Bake Away | 102582758877183 | 17841458645761958 (bake_away_sl) |

Always confirm account names with `get_connectors` before posting. Never post one brand's content to another
brand's page. Before using an Instagram account, check it is listed as active (not in `inactive_accounts`);
if a brand's Instagram becomes active, set `brands[].channels.instagram.active = true` (and the account id).

## Falcon: posting (every day)

1. Work out today (Colombo). If `cycleDay(today)` is `rest`: add a log line "Rest day." (who: Falcon) only if no
   log line exists for today, commit, push, stop.
2. For each queue item with `date == today`:
   - `status == "posted"` → skip. `status == "hold"` → skip (Black Panther the Guardian held it; see its `error`).
   - Item with a `slot` (TSG twice-daily posts) → skip: the "TSG twice daily" task posts those.
   - `status == "needs_image"` → ask Scarlet Witch first (section below). If still no image → `status: "skipped"`,
     `error: "No image"`, continue.
   - `status == "ready"` → confirm the image URL returns HTTP 200 (curl -I). For each active channel of its brand
     that is not already in `posted`:
     - Facebook: `execute_action` connector `facebook_organic`, action `create_photo_post`,
       params `{image_url, caption}` → store `posted.fb_post_id`.
     - Instagram: action `create_image_post`, params `{image_url, caption, alt_text}` (alt_text: one sentence
       describing the image) → then `get_data` (fields media_id, media_caption, media_permalink, date_preset
       last_1dT) to store `posted.ig_permalink`. Before posting, if a caption from the last 3 days starts with
       this caption's first line, treat it as already posted.
     - Item with `video` (MP4 URL): Facebook `create_reel` (params video_url, description) and Instagram
       `create_video_post` (video_url, caption) instead.
   - When every active channel is done: `status: "posted"`, `posted.at` = Colombo time "YYYY-MM-DD HH:MM".
     If a channel fails: keep the others, set `error` to a short plain reason (e.g. "Instagram needs sign-in"),
     `status: "failed"` only if nothing was posted.
3. Add one log line (who: Falcon) summarising what went out, set `plan.updated`, commit
   ("Marketing: Falcon posts <date>") and push to `main`.

## Falcon: TSG twice daily (owner's request, 22 Dec 2026)

Trace Solutions Global posts EVERY day (no rest days), twice: `slot: "morning"` at about 9:47 and `slot: "evening"`
at about 16:47 Colombo, on every active TSG channel (Facebook and Instagram). The "TSG twice daily" scheduled task
runs at both times: it posts the TSG item with `date == today` and the slot for that run (morning before 13:00,
evening after), exactly as Falcon step 2 describes. Only `status: "ready"` items go out; `hold` means the owner
has not approved it yet: skip it and do not post anything in its place.

## Scarlet Witch: making content

- **tsg (Trace Solutions Global)**: real website screenshots only. Take screenshots of tracesolutionsglobal.com
  pages or `demos/*` with Playwright from the repo files (1440x900 desktop or 390x844 phone, deviceScaleFactor 2),
  then `python3 -I marketing/tools/make_tsg_post.py OUT SHOT "KICKER" "Line 1|Line 2" "Footer" [phone]`.
  Rotate through the services: business websites, online stores, booking & web apps, social media management,
  Google & Meta ads, lead generation, email marketing, automations, WhatsApp & chatbots, hosting care & SEO.
  Demo sites are concepts: say "a ... concept we designed", never call them clients. No invented reviews,
  results or numbers.
- **tsc (Trace Street Clothing)**: use the ready-made product posters in `marketing/assets/tsc/` (one design per
  post, do not repeat a design within 10 posting days). Captions: short, streetwear tone, end with
  "DM us to order 📩" and the hashtags used in existing items. Caption ideas: the owner's 25-day planner sheet.
- **ba (Bake Away)**: realistic home-kitchen photos. Canva `generate-image` with `photo_prompt`, aspect ratio
  PORTRAIT_4_5. It must look like a believable phone photo: no text, no warped hands, cutlery or shapes;
  regenerate once if it looks fake. Get it full size by adding a page sized to the image in Canva design
  DAHcYP4qCaw ("Bake Away photo exports"), insert it full-bleed, export that page as JPG (quality 95).
  Save as `marketing/assets/ba/<id>.jpg` (1080x1350, JPEG under 8 MB). No logo or text on photos.
  Captions end with the WhatsApp + address lines used in existing items. No invented prices or offers.
- Save every image as a 1080x1350 JPEG, set `status: "ready"`, commit, push, and wait until the raw URL
  returns 200 before Falcon posts it.

## Captain America: Sunday planning

1. For each brand, list the posting days in the next 14 days (on/after its `start`). Add a queue item for every
   posting day without one: `{id, brand, date, type, title, image, caption, status: "needs_image" or "ready",
   made_by: "Scarlet Witch", posted: {}}` (+ `photo_prompt` for Bake Away). Mix formats; avoid repeating a topic within
   a week.
2. Let Scarlet Witch make the images for items due in the next 7 days.
3. Keep the queue tidy: leave posted items in place (the dashboard shows history).
4. Add a log line (who: Captain America) summarising the fortnight.
5. **TSG is different** (owner's request, 22 Dec 2026): plan TWO TSG items for EVERY day of the next 7 days (no rest
   days), one `slot: "morning"` and one `slot: "evening"`. Every new TSG item starts as `status: "hold"`,
   `error: "Waiting for the owner to approve"`, and needs its image made now. Then email the owner
   (Gmail send_message to azaamdilshan@gmail.com only) "For your approval: N Trace Solutions Global posts": a numbered
   list with date, slot, title, inline picture and caption (at most 9 pictures per email; send more emails if
   needed). Never post a TSG item the owner has not approved; when he approves in chat, set them `ready`.

## Hawkeye: ads (read-only)

Use Adspirer Social Ads: `meta_ads_read` (list_tools → get_tool_schema → execute) for the active Meta account
(Azaam Dilshan, 299114322563233), last 7 days: spend, impressions, clicks, CTR, results, cost per result per
campaign. Write `data/ads.json`:
`{updated, account, period, summary: {"Spend": ..., "Results": ..., "Cost per result": ..., "Clicks": ..., "CTR": ...},
campaigns: [{name, status, spend, results}], recommendations: [3 short suggestions]}`.
Never call `meta_ads_write` or anything that changes ads. If there are no active campaigns, say so in
`recommendations` and suggest one simple boosted post idea per brand.

## Vision: insights

Use Windsor.ai `get_data` (call `get_fields` first) for `facebook_organic` (all three pages) and `instagram`
(active accounts), last 7 days: followers, reach/impressions, engagement. Write `data/insights.json`:
`{updated, period, pages: [{name, followers, reach, engagement}], highlights: [2–3 short observations, e.g. best post]}`.

## Rules

- Post only to the accounts listed above. Never post to Stories. Never post the same item twice.
- Never change ad budgets, campaigns or page settings. Never delete posts.
- Keep JSON valid (run `python3 -I -m json.tool` on each file before committing).
- Every run ends with commit + push to `main` so the dashboard updates.
