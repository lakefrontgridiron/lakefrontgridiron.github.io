"""Writes the two sign-up pages for lakefrontgridiron.com: /check-email/ (after the form) and /welcome/ (after the confirm tap)."""
import os, sys
root = sys.argv[1]
GA = ('<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PCNRM3PN"></script>'
      '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());</script>')
CSS = """:root{color-scheme:light dark;--bg:light-dark(#F3EFE7,#0A101C);--card:light-dark(#FFFFFF,#121B2C);--ink:light-dark(#17181B,#E9ECF2);--mute:light-dark(#5E6066,#9AA4B5);--line:light-dark(#E2DACB,#243149);--navy:#0F2740;--orange:#BE4C0C}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 'Source Serif 4',Georgia,serif}
.top{background:var(--navy);color:#fff;padding:16px}.brand{max-width:640px;margin:0 auto;display:flex;align-items:center;gap:12px}
.brand img{width:52px;height:52px;border-radius:10px}.brand a{color:#fff;text-decoration:none;font:700 26px/1.1 Oswald,Arial,sans-serif;text-transform:uppercase;letter-spacing:.5px}
.stripes{height:14px;background:linear-gradient(var(--navy) 0 4px,var(--orange) 4px 10px,#fff 10px 12px,var(--navy) 12px)}
main{max-width:640px;margin:0 auto;padding:28px 16px}.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px 20px}
h1{font:700 34px/1.15 Oswald,Arial,sans-serif;text-transform:uppercase;margin:0 0 10px}p{margin:0 0 14px}
.btn{display:inline-block;background:var(--orange);color:#fff;text-decoration:none;font:700 16px/1 Inter,Arial,sans-serif;padding:13px 18px;border-radius:8px;margin:6px 8px 4px 0}
.btn.ghost{background:transparent;box-shadow:inset 0 0 0 2px #4A8FB8;color:var(--ink)}
.src{color:var(--mute);font:14px/1.5 Inter,Arial,sans-serif}footer{text-align:center;color:var(--mute);font:13px/1.6 Inter,Arial,sans-serif;padding:8px 16px 40px}"""
def page(title, h1, body):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{GA}<title>{title}</title><meta name="robots" content="noindex">
<link rel="icon" href="../logos/c-bears.png"><link rel="apple-touch-icon" href="../logos/c-bears.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Inter:wght@400;600;700&family=Source+Serif+4:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="top"><div class="brand"><img src="../logos/c-bears.png" alt="Lakefront Gridiron logo"><a href="../">Lakefront Gridiron</a></div></header><div class="stripes"></div>
<main><div class="card"><h1>{h1}</h1>{body}</div></main>
<footer>Lakefront Gridiron is an unofficial Chicago Bears fan newsletter.<br>Not affiliated with the Chicago Bears or the NFL.</footer></body></html>
'''
pages = {
 "check-email": page("One more step | Lakefront Gridiron", "One more step.",
    '<p>We just sent you an email from Lakefront Gridiron. Open it and tap the button to confirm. That is how we know it is really you.</p>'
    '<p>Don\'t see it? Give it a minute, then look in Promotions or spam. It comes from hello@lakefrontgridiron.com.</p>'
    '<p><b>Using Gmail?</b> If you find it under Promotions, drag it to your main inbox and say yes when Gmail asks about future messages. Then every issue lands where you will see it.</p>'
    '<p><a class="btn" href="../">Back to Lakefront Gridiron</a></p>'
    '<p class="src">No emails start until you confirm.</p>'),
 "welcome": page("You're in | Lakefront Gridiron", "You're in.",
    '<p>You are on the list. The email comes Monday, Wednesday and Friday, plus before and after every Bears game.</p>'
    '<p><b>One tip for Gmail.</b> If an issue lands under Promotions, drag it to your main inbox and say yes when Gmail asks about future messages. It comes from hello@lakefrontgridiron.com.</p>'
    '<p>Have a score guess or a take on the next game? Send it in the Huddle. It goes up with the next issue, first name only.</p>'
    '<p><a class="btn" href="../">Go to today\'s page</a><a class="btn ghost" href="../#huddle">The Huddle</a></p>'
    '<p class="src">Every email has an unsubscribe link, so you can leave any time.</p>'),
}
for name, html in pages.items():
    os.makedirs(os.path.join(root, name), exist_ok=True)
    open(os.path.join(root, name, "index.html"), "w", encoding="utf-8").write(html)
    print("wrote", name, len(html))
