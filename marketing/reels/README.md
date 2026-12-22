# Daily concept reels (Trace Solutions Global)

One new 25–35 second vertical reel every day, in the dark-green UI-motion style
(bold headline that rises word by word, app-style cards, search bars, phones,
notifications, push transitions, logo end card).

## Files
- `engine.js` – drawing engine: palette, fonts, headline, card, searchBar, resultRow,
  notif, btn, phone, tap, counter, logo, spark, endCard, scene runner.
- `example-invisible.html` – reel 1. Copy it to make a new reel: change `SCENES`.
  Each scene: `{t0, dur, head:"Text with *green words*", draw(lt,t){...}}`.
  `window.setStarts([...])` retimes scene starts from the voice's word timings.
- `render.js` – `node render.js page.html starts.json|- SECONDS out.mp4` (720x1280, 30 fps).
- `reel_audio.py` – `python3 reel_audio.py events.json voice.mp3 out.wav`: music, sound
  effects and the voice, mixed and ducked. events keys: dur, whoosh, pop, ping, click,
  boom, chime, fail, ring, riser, drop (times in seconds).
- Final: `ffmpeg -i video.mp4 -i out.wav -c:v copy -c:a aac -shortest final.mp4`, then
  `loudnorm I=-14` is already applied by reel_audio.py.
- Record every reel in `marketing/data/reels.json`. Finished MP4s go in
  `marketing/assets/reels/` (public URL for posting).

## Rules
- Script ≤ 75 words, one idea, hook in the first 2 seconds, ends with
  "Build your free website concept today, at tracesolutionsglobal dot com."
- No invented numbers, results, reviews or clients. Demo businesses are made-up
  examples (City Cakes etc.), never a real Sri Lankan business.
- Original visuals only; never copy another brand's video or script.
- Voice: ElevenLabs "Lowen" (nk0usweVNvjT3nFiGiVj), model eleven_v4, one take.

## Concept bank (use in order, then write new ones)
1. Invisible without a website (done: reel-01)
2. "Message me for price" loses customers – show a menu with prices and a WhatsApp order button
3. 3 a.m. customer – your website takes bookings while you sleep
4. Instagram-only business: the algorithm decides who sees you; a website you own
5. Before / after: a business card vs. a phone website that loads in 2 seconds
6. "Where are you located?" asked again and again – a map, hours and directions on one page
7. The 5-second test: what a visitor needs to see first
8. Google Business Profile + website = found twice
9. Bakery example: cake gallery, sizes, order form straight to WhatsApp
10. Gym example: class times, trainers, a free-trial button
11. Salon example: services, prices, book a slot
12. Pay once, the website is yours – no monthly rent
13. Your website, live in 1–2 days – the build, step by step
14. Free website concept – what you get before you pay anything
