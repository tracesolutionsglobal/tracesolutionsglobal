"""Builds dashboard/posts.json from december-plan.json. Run after any plan change, then republish the artifact."""
import json, os, shutil
here = os.path.dirname(os.path.abspath(__file__))
plan = json.load(open(os.path.join(here, 'december-plan.json')))
out = []
for p in plan['posts']:
    img = os.path.join(here, 'december', p['file'])
    has_img = p.get('image_ready') and os.path.exists(img)
    if has_img:
        shutil.copy(img, os.path.join(here, 'dashboard', 'img-' + p['file']))
    status = 'posted' if p.get('ig_permalink') else ('ready' if has_img else 'planned')
    out.append({k: p.get(k) for k in ('n', 'date', 'theme', 'caption', 'ig_permalink', 'fb_post_id', 'posted_at')} | {'type': p.get('type', 'poster')} |
               {'status': status, 'image': ('img-' + p['file']) if has_img else None,
                'canva': ('https://www.canva.com/design/%s/edit' % p['canva_design_id']) if p.get('canva_design_id') else None})
data = {'updated': __import__('datetime').datetime.now(__import__('zoneinfo').ZoneInfo('Asia/Colombo')).strftime('%Y-%m-%d %H:%M'),
        'launch': {'date': '2026-11-30', 'theme': 'Christmas Offers Are Coming', 'image': 'launch.jpg',
                   'ig_permalink': 'https://www.instagram.com/p/DgXDT2LkT2b/'},
        'posts': out}
json.dump(data, open(os.path.join(here, 'dashboard', 'posts.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote', len(out), 'posts;', sum(1 for x in out if x['image']), 'with images')
