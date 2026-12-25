#!/usr/bin/env python3
"""Lakefront Gridiron builder, v11.5 (v11.5, Dec 25, Chris asked for an "Add to home screen" button on phones: it sits under the two header buttons on the live page, shows only on iPhone, iPad and Android, and hides once the site is opened from the home screen. On Android it opens the browser's own install box when there is one; on iPhone, which allows no such box, it shows the steps. manifest.webmanifest and icons/ in the repo root go with it. When opened from the home screen, the page reloads after 30 minutes in the background, so nobody sees an old issue. v11.4, Dec 12, Chris asked for links to the social accounts, without X: SOCIALS lists them and h_social() shows them as small text buttons, in the footer under every tab and once in About. No platform logos; the only logo on the site is our own. v11.3, Dec 12, Chris asked for the welcome video on the site: content.clips = [{id, title, note, alt, media {type, src}, poster, today}] is a list of character videos that are not Gus's postgame piece. Each shows as a card like the Gus card: on Today, under the headline, while its today is true, otherwise on the Fun tab under Gus. With no clips key nothing changes. v11.2, Dec 11, Chris asked for a link to the CHGO video in his Kmet pick once Today's video had moved on: content.feature.video = {title, channel, url, note} shows inside the Chris's pick card, as a thumbnail that plays on the page, whenever Today's video is a different video; while they are the same it shows once, under the card. v11.1, Dec 10, Chris asked for thumbs up and down on his pick: the feature card carries the same Yes and No buttons as his instant take, counted in Google Analytics as the event pick_rating with take_id set to feature.id, and a Tell me why link to hello@ (live page only). v11.0, Dec 10, Chris asked for a written piece of his own over Today's video: content.feature = {label, title, paras, note, sources, today} shows as a card at the top of Today, labeled "Chris's pick" unless label says otherwise, right above Today's video, while today is true (the default). A YouTube link with t= or start= in it now starts the player on the page at that second, and Watch on YouTube keeps the time. With no feature key nothing changes. v10.9, Dec 7, Chris asked: the email's Pass it on line tells readers to tap Get the email at lakefrontgridiron.com, the Kit sign-up form, in place of asking on the site or replying to be added. v10.8, Dec 6, Chris said the characters do not need an AI label on every card or video: About says it once (HOW_MADE names Ray, Dee, Gus, Dibs and Poppy as AI characters with AI voices), and the Gus card shows gus.label only if the content gives one. v10.7, Dec 6, Chris asked for three postgame pieces. content.take = {title, label, paras, id, today} is his instant take: a card on Today right under the headline, labeled as one fan's view, with thumbs up and down that count in Google Analytics (event take_rating) and a Tell me why link to hello@. content.fan_pbp = {title, note, moments [{clock, play, fans, opp, mood, top}], sources, today} is the fan play-by-play: the game's big moments with what fans said at each; it shows on the Fans tab under Fan Pulse, and on Today as a short card of the moments marked top while today is true. content.gus = {title, note, label, media {type, src}, poster, today} is Gus the goose's postgame piece (The Last Honk): on Today while today is true, otherwise at the top of the Fun tab. With none of these keys nothing changes. v10.6, Dec 6, Chris asked that both injury reports show a game status for every player, the way the official report does: a "Game status" column after Fri with Out, Doubtful, Questionable, Inactive or a dash. A row may carry game; if it does not, the builder reads the designation from the start of status ("Out. ...", "Questionable. ...", "No game status ..." is a dash, "Reported: ..." is Not out yet). The rest of status shows as a small note under the player's name (game_status). v10.5, Dec 5, Chris could not read the Crowd read lines under the videos: they were dark text on the navy card. Crowd read is now light text on navy. Orange used as text has two new shades, --otext for the page and cards (darker on light, lighter in dark mode, where the old orange was hard to read on every link) and --onavy for text on navy; --orange stays for buttons, badges and borders. Colors only; nothing else changed. v10.4, Dec 4, Chris said the Sources lines clutter the page: every Sources line now folds behind a tap, shown closed as "Sources (5)" (h_src), and About gains "Sources for this issue", every source grouped by section (sources_index, SRC_GROUPS). Content keys did not change; a run writes sources as before. v10.3, Dec 4, Chris asked that readers be told to drag the email into their main inbox, after issue #5 landed in Gmail's Promotions tab: the line under the Get the email form says so, and the short email's footer carries one line about it (INBOX_TIP). The sign-up pages say it too; they come from tools/make_signup_pages.py. v10.2, Dec 4, Chris asked for expert game predictions and scores for the upcoming game: next_game.experts = {note, rows [{who, outlet, winner, bears, opp, url, via}], sources} shows as "Expert picks" on the Game tab, right under the line and odds, with one line on Today. The builder counts the picks and works out the average score itself (expert_tally); nobody types a tally. next_game.picks stays, for models and betting leans, and is titled "Models and betting leans" when expert picks are shown. With no experts key nothing changes. v10.1, Dec 4, Chris asked for the comments under each video to be read: a video item may carry crowd = {n, line, pushback, show_line}, shown under its card as "Crowd read"; show_line (how the comments took the show itself) is stored but only shown when CROWD_SHOW_RECEPTION is True. Fan Pulse may carry words = [{w, n}] and words_note, shown as "Words of the week". v10.0, Dec 4, Chris asked for more of the fan theme the same day: Fan Pulse shows the week so far from fan_pulse.trend = [{day, line, n, pos, neg, mixed}], one row for each day it was read, with a bar for the share of comments that were positive; a "Send your take" card under it and a link in the Fan voice card on Today, so readers answer the crowd; About tells where the site came from (a daily email for family and friends) and calls it one stop for Bears fans; HOW_MADE says Chris chose the sources and checks the site as it updates; the join line, the page description and the share text say "one stop". v9.9, Dec 4, Chris asked for the fan voice up front: a tagline (TAGLINE) under the wordmark, in the email masthead and in About; the Huddle tab is now the Fans tab and holds Fan Pulse, The Huddle and Fan reactions (Fan reactions moved from Watch); a Fan Pulse section from content.fan_pulse = {title, note, quote {text, who, url}, bears {title, mood, themes [{title, text, links}]}, opp {the same, for the next opponent's fans}, sources}; a Fan voice card at the top of Today with the quote of the day and one mood line for each fan base; and a "how it is made" line in About (HOW_MADE). With no fan_pulse key nothing new shows except the tagline and the Fans tab. Section ids did not change, so every old #huddle and #fans link still works. v9.8, Dec 3, Chris left the colors to Claude: the page, the email and the charts use the logo's navy #0F2740 in place of the Bears' exact navy, and orange #BE4C0C, the logo star's orange darkened so white text on it stays readable, in place of the Bears' exact orange. Nothing else changed. v9.7, Dec 3, Chris picked the new logo: the header shows the wordmark, LAKEFRONT over GRIDIRON with one lake-blue line and a six-pointed star, built from text (WORDMARK), in place of the picture and the plain name. The small square logo is the LG badge; the logo files keep their old names, so logos/c-bears.png is now the LG badge. logos/share.png is the new link-preview image. Content keys did not change. v9.6, Dec 3, Chris asked: Today leads with "Today's video" from content.daily_video = {title, channel, url, note, why}, picked by the rules in tools/RUN_RULES.md, and not with the first Most watched item (a two-hour full game had landed there). No pick shows on a game day. If daily_video is missing, Today falls back to the first Most watched video that plays on the page. The Watch tab gains "This week's picks" from content.week_picks and "Rewatch the game" from content.replay = {title, note, items, sources}. v9.5, Dec 3, Chris asked: the Huddle form moves to the bottom of the Huddle tab with a Send yours button at the top; TikTok, X and Facebook links show as a tile that loads the post on the page when pressed (embed_of, h_etile); every other inline link is a small button named for the outlet (h_pill, OUTLETS). Sources lines are unchanged. v9.4, Dec 3, Chris asked for fewer text links: any link to a YouTube video that used to be words ("Watch (YouTube)", a Slobby button) is now a thumbnail that plays on the page. h_link does it for every inline link, and Slobby's corner shows its video buttons as video cards. Content keys did not change. v9.3, Dec 3, Chris asked: the line under the Get the email form tells readers to check their email and tap Confirm, and to look in Promotions or spam. The check-email/ and welcome/ pages in the repo are made by tools/make_signup_pages.py, not by this builder. v9.2, Dec 3, Chris agreed to Google Analytics: the GA_TAG constant puts Google's tag in the head of the live page only, each tab or section opened is counted as a page view, and About gets a Privacy line. v9.1, Dec 3, Chris asked: a quarterback film block in the Videos section from content.qb = {title, note, items, sources}, shown right after Coach's Corner, and one video under the power rankings table from rankings.video = {title, channel, url, note, heading}. v9.0, Dec 3, the redesign Chris asked for: a short header with two buttons, "Get the email" and "Share", on every tab; the day's headline first on Today, then the top video, the rundown, the next game and the news; the note from Chris folds into one line; the twelve tabs are grouped into seven (Today, Game, News, Watch, Stats, Huddle, More) with the old sections inside them, so every old #tab link still works; an About section with reader credits (content.credits adds to it); link-preview tags for texts and social; a game-day block at the top of Today from content.gameday, with the pregame, in-game and postgame shows; an optional visitor counter (GOATCOUNTER) and a real Kit sign-up form (KIT_FORM_ID). Content keys are unchanged apart from the optional gameday.shows, gameday.tv and credits. v8.4, Dec 3, Chris asked: the Archive tab groups issues by game week. An archive entry may carry a third item, the game week label, like "Week 13 vs Jaguars"; entries with the same label sit under one heading, and entries with no label sit under "Earlier issues". v8.3, Dec 3, Chris asked: YouTube videos show a thumbnail and play on the page, so readers stay on the site; each card has "Next video" and "Watch on YouTube". The thumbnail and the player load from YouTube itself (i.ytimg.com and youtube-nocookie.com); nothing is copied to the site. Other video links (X, TikTok, Facebook) still open in a new tab. A Huddle item can carry links: [{url, text}] for posts a reader shared, and the new kind "Shared" groups them. A video item with embed false, or from the NFL's own channel, links out to YouTube instead of playing on the page. The email's question box ends with a standing "Ideas welcome" line. v8.2, Dec 2: Chris changed "family and friends" to "Bears fans" in the email, the Huddle and the footers, and the build writes out/sitemap.xml for search engines (home page plus every archive page; copy it to the repo root with each issue). v8.1, Dec 2: "Pass it on" now points to a "Get the email" form in the first card of the Today tab. The form opens the reader's own email app with a request to be added, subject "Add me", addressed to HUDDLE_EMAIL; the page sends nothing itself, and nobody is added until Chris says so. In the email, the Pass it on box links to the site for it. content.share_line still rewords the email line for one issue. v8.0, Dec 2: the site and the email are both named Lakefront Gridiron. "Bears HQ" and "The Daily Bears" are retired. The site lives at https://lakefrontgridiron.com, so content.hq_url should be that address. The Huddle tab has a form for a score guess or a take: it opens the reader's own email app with the message filled in, subject "Huddle", addressed to HUDDLE_EMAIL (content.huddle.email can change it; content.huddle.form set to false hides it). Nothing is sent from the page itself. Content keys are otherwise unchanged. v7.1, Dec 2: the Bears team logos are gone. Every logo spot now shows the Lakefront Gridiron "Lake Effect" mark, Chris's own logo (the logo files keep their old names, so c-bears.png is now the Lake Effect mark). The header logo sits on the navy band with no white frame, the footer shows the mark small, alt text names Lakefront Gridiron, and the footer no longer says team logos are Bears trademarks. v7.0, Dec 1: v7.0, Dec 1: the opponent's injury report and injured reserve move from the Next game tab to the Injuries tab, right under the Bears' own tables (Bears report, opponent report, Bears injured reserve, opponent injured reserve), so readers see both teams in one place; the Next game tab keeps a one-line pointer. The content keys are unchanged: next_game.opp_injuries and next_game.opp_ir. v6.9, Dec 1: the Next game tab gains the opponent's strengths and weaknesses, a Bears-vs-opponent "Tale of the tape" with NFL ranks, the opponent's rank strip, leaders (with the sack leader), injury report and injured reserve, all from optional next_game keys; the Injuries tab roster block is titled "Roster moves and team news" and shows its sources. v6.8, Nov 30: "Pass it on" moves to the top of the email, right under the masthead, and to the top of the Today tab, so it does not get buried; content.share_line can reword the email line for one issue. v6.7, Nov 30: issues go out Mon, Wed and Fri plus pregame and postgame on game days, so "every evening" becomes "with each issue"; a standing "Pass it on" card on the Today tab; the welcome note (content.welcome) also shows at the top of Today. v6.6, Nov 30: Press conferences moves from Videos to its own tab after Opinions, grouped by the day posted (item key "day"). v6.5, Nov 30: the email NEW line and the page's NEW bar say what the orange NEW tag and the tab bubbles mean. v6.4, Nov 30: a Press conferences block in Videos (content.pressers, from the official @ChicagoBears channel), and Slobby the Bear videos shown only in the Fun tab, with one pointer in Videos. v6.3, Nov 29: a "Pass it on" line under the question box invites readers to forward the email or text it, and to ask Chris to add people to the list. v6.2, Nov 29: emails use background-color and bgcolor, which Gmail keeps (it drops the background shorthand), and the email button reads "Go to Bears HQ Newsletter" under the headline in every issue. Chris approved this as the template, Nov 29; v6.1 rewords the Huddle pointer. v6 is v5 plus a Fan reactions tab with clips and fan posts, the weekly Coach's Corner with Jeff Joniak in Videos, and The Huddle tab for family and friends, with videos and voice messages).

Usage: python3 bears_builder.py content.json logos_dir out_dir [last_issue.json]
  last_issue.json is the last issue's content (the artifact's data/latest.json, saved BEFORE today's edits).
  With it, the builder tags what is new since that issue. Without it, it reuses the tags saved in content["_new"]
  when they are for the same date (the game-day editions), and otherwise shows no tags.
  No tags in the first issue after a Bears game: that issue is all new.
Writes:
  out_dir/email_short.html     DEFAULT daily email. Brief: welcome note (while content has "welcome"), headline,
                               Bears HQ button, teasers, family and friends question. One inline image: att0 logos/c-bears.png
  out_dir/email_kit.html       the same short email for a Kit broadcast (written only when content.hq_url is the site, not claude.ai).
                               No attachment: the logo loads from hq_url/logos/c-bears.png. Kit adds the unsubscribe link and mailing address.
  out_dir/email.html           email HTML. Inline images, attached in this order:
                               att0 logos/c-bears.png, att1 logos/helmet.png,
                               att2 charts/power.png, att3 charts/offense.png,
                               att4 charts/defense.png, att5 charts/chances.png
  out_dir/charts/*.png         the four chart images (also used by nothing else)
  out_dir/index.html           Bears HQ page (tabs, interactive charts, archive)
  out_dir/archive/DATE.html    same page for the archive
  out_dir/data/latest.json     today's content with the NEW-tag record added. Publish THIS file as data/latest.json
Content schema: see the Bears HQ artifact's data/latest.json.
"""
import json, sys, os, html, math, hashlib, datetime

SITE_NAME = "Lakefront Gridiron"
HUDDLE_EMAIL = "hello@lakefrontgridiron.com"
NAVY, ORANGE, CREAM, PEACH, PAGE = "#0F2740", "#BE4C0C", "#F4EFE6", "#FBEAE3", "#E9E4DA"
SANS = "Arial,Helvetica,sans-serif"


def e(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def pct(v):
    if v is None or v == "":
        return "-"
    if isinstance(v, str):
        return v
    return f"{v:.0f}%" if v >= 1 else "<1%"


def implied(odds):
    """American odds string like '+850' or '-155' to implied percent."""
    o = int(str(odds).replace("+", ""))
    return 100 / (o + 100) * 100 if o > 0 else -o / (-o + 100) * 100


def ordinal(n):
    n = int(n)
    return f"{n}th" if 10 <= n % 100 <= 20 else f"{n}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def fair_odds(p):
    """A percent chance written as regular (American) odds with no house cut, rounded to the nearest 5."""
    if not isinstance(p, (int, float)) or p <= 0 or p >= 100:
        return "-"
    o = (100 - p) / p * 100 if p < 50 else -p / (100 - p) * 100
    o = int(round(o / 5.0)) * 5
    return f"+{o}" if o > 0 else str(o)


def rank_text(r):
    return ordinal(r["rank"]) + (" (tie)" if r.get("tie") else "")


# ---------------------------------------------------------------- NEW tags
def _norm(s):
    return " ".join(str(s or "").lower().split())


def _dig(d, path):
    for k in path.split("."):
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def _fp(x):
    return hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:10]


PILL = '<mark class="nw">New</mark>'
NEW_TAGS_FROM = "2026-11-30"  # no tags on issues dated before this: the first issue readers saw (Nov 29) is clean


class NewTags:
    """Works out what is new since the last issue, so the page can mark it in Bears orange.

    prev is the last issue's content (the artifact's data/latest.json, saved before today's edits).
    Tags are OFF when there is no last issue, and in the first issue after a Bears game (today's content
    holds more games than the last issue's): that issue is all new, so nothing is tagged.
    Tags are also OFF for issues dated before NEW_TAGS_FROM.
    The result is saved in content["_new"], so a same-day rebuild with no prev file (the game-day
    editions) shows the same tags.
    Modes: "link" = a cited item; new when neither its link nor its text was in the last issue.
           "text" = a plain string. "row" = a table row or tile; new when anything in it changed.
           "sec"  = a whole block; new when anything in it changed."""

    def __init__(self, c, prev=None):
        self.c, self.prev, self.on, self.since, self.keys, self.counts = c, None, False, "", set(), {}
        saved = c.get("_new") or {}
        if prev is not None and prev.get("date") != c.get("date"):
            more_games = len(_dig(c, "stats.games") or []) > len(_dig(prev, "stats.games") or [])
            self.prev, self.on = prev, (not more_games) and str(c.get("date", "")) >= NEW_TAGS_FROM
            try:
                d = datetime.date.fromisoformat(prev["date"])
                self.since = f"{d:%a}, {d:%b} {d.day}"
            except Exception:
                self.since = "the last issue"
        elif saved.get("date") == c.get("date"):
            self.on, self.since, self.keys = bool(saved.get("on")), saved.get("since", ""), set(saved.get("keys", []))

    def is_new(self, path, item, mode="link"):
        if not self.on or item is None:
            return False
        key = f"{path}|{_fp(item)}"
        if self.prev is None:
            return key in self.keys
        old = _dig(self.prev, path)
        if mode == "sec":
            new = old is None or _fp(old) != _fp(item)
        else:
            old = old if isinstance(old, list) else []
            if mode == "row":
                new = _fp(item) not in {_fp(o) for o in old}
            elif mode == "text":
                new = _norm(item) not in {_norm(o) for o in old}
            else:
                urls = {o.get("url") for o in old if isinstance(o, dict) and o.get("url")}
                texts = {_norm(o.get("text") or o.get("title")) for o in old if isinstance(o, dict)}
                new = not ((item.get("url") and item["url"] in urls) or _norm(item.get("text") or item.get("title")) in texts)
        if new:
            self.keys.add(key)
        return new

    def tag(self, path, item, mode="link"):
        return PILL + " " if self.is_new(path, item, mode) else ""

    def save(self):
        return {"date": self.c.get("date"), "on": self.on, "since": self.since, "keys": sorted(self.keys)}


def new_line_email(c, N):
    """One line for the email: how many new items each Bears HQ tab holds since the last issue."""
    if N is None or not N.on or not N.counts:
        return ""
    hq, names = c.get("hq_url", ""), dict(TABS)
    parts = " &middot; ".join(f'<a href="{e(hq)}#{k}" style="color:#1B1B1B">{e(names[k])} {n}</a>' for k, n in N.counts.items())
    return (f'<p style="margin:14px 0 0;font-family:{SANS};font-size:13px;line-height:21px;color:#444">'
            f'<span style="background:{ORANGE};color:#fff;font-size:11px;font-weight:bold;letter-spacing:1px;padding:2px 6px;border-radius:4px">NEW</span> '
            f'on the site since {e(N.since)}: {parts}<br>On the page, every new item has an orange NEW tag, and the orange bubble on each tab counts what is new.</p>')


EMAIL_BTN = "Go to Lakefront Gridiron"
EMAIL_SHARE = "Forward this to anyone in Bears Nation who would want it. To get their own copy, they can tap Get the email at lakefrontgridiron.com."
HQ_SHARE = "Know someone in Bears Nation who would like this? Send them this page. To get the email yourself, ask here and Chris will add you to the list."
EMAIL_SHARE_SITE = ("Forward this to anyone in Bears Nation who would want it. To get their own copy, they can tap ", "Get the email at lakefrontgridiron.com", ".")


def kit_safe(h):
    """Kit's template styles bare paragraphs (its own font and text color). Give every paragraph its own font and color so the email looks the same there."""
    import re

    def fix(m):
        st = m.group(1).rstrip(";")
        if "font-family" not in st:
            st += ";font-family:Georgia,serif"
        if not re.search(r"(?:^|;)\s*color:", st):
            st += ";color:#1B1B1B"
        return f'<p style="{st}"'
    return re.sub(r'<p style="([^"]*)"', fix, h)


def gmail_safe(h):
    """Gmail drops the CSS background shorthand from drafts. Use background-color, and add bgcolor to table cells."""
    import re
    h = re.sub(r"background:(#[0-9A-Fa-f]{3,6})", r"background-color:\1", h)
    return re.sub(r'<td([^>]*?)style="([^"]*?)background-color:(#[0-9A-Fa-f]{3,6})', r'<td\1bgcolor="\3" style="\2background-color:\3', h)


JK_TITLE, JK_LINK = "Coach's Corner with Jeff Joniak", "Watch this week's episode"
PR_TITLE = "Press conferences"
PR_NOTE = "Coaches and players at the podium this game week, from the Bears' official YouTube channel. Newest first. Several go up each week after practice."

LEG = ["#BE4C0C", "var(--win)", "#7A8CA8", "#D9A441", "#4E8F6B"]

# ---------------------------------------------------------------- stats helpers
OFF = [("pf", "Points scored"), ("tot", "Total yards"), ("pass", "Passing yards"), ("rush", "Rushing yards"),
       ("sacked", "Sacks allowed"), ("giveaways", "Turnovers")]
DEF = [("pa", "Points allowed"), ("yds", "Yards allowed"), ("pass", "Passing yards allowed"), ("rush", "Rushing yards allowed"),
       ("sacks", "Sacks"), ("ints", "Interceptions"), ("takeaways", "Takeaways")]


def totals(games):
    t = {}
    for side, keys in (("off", OFF), ("def", DEF)):
        for k, _ in keys:
            vals = [g[side][k] for g in games]
            t[f"{side}.{k}"] = (sum(vals), sum(vals) / len(vals))
    return t


def season_rows(st):
    """Season total, per-game number and NFL rank for every toggle measure."""
    t, rk, rows = totals(st["games"]), st.get("ranks", {}), []
    for side, keys in (("off", OFF), ("def", DEF)):
        for k, lab in keys:
            tot, avg = t[f"{side}.{k}"]
            r = rk.get(side, {}).get(k)
            rows.append([lab, f"{tot:,}", f"{avg:.1f}", rank_text(r) if r else "-"])
    return rows


# ---------------------------------------------------------------- charts (PNG for email)
def make_charts(c, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#999", "axes.labelcolor": "#333", "xtick.color": "#333", "ytick.color": "#333"})
    os.makedirs(os.path.join(out, "charts"), exist_ok=True)
    cols = [ORANGE, NAVY, "#7A8CA8", "#D9A441", "#4E8F6B"]
    # power rankings
    ph = c["power_history"]
    fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=150)
    for i, (name, vals) in enumerate(ph["series"].items()):
        xs = [w for w, v in zip(ph["weeks"], vals) if v is not None]
        ys = [v for v in vals if v is not None]
        ax.plot(xs, ys, marker="o", lw=2.4 if i == 0 else 1.8, color=cols[i % len(cols)], label=name)
    ax.invert_yaxis()
    ax.set_ylim(16.5, 0.5)
    ax.set_yticks([1, 4, 8, 12, 16])
    ax.set_xticks(ph["weeks"])
    ax.set_xlabel("Rankings published entering week")
    ax.set_ylabel("Rank (1 = best)")
    ax.grid(axis="y", color="#e5e5e5")
    ax.legend(frameon=False, ncol=len(ph["series"]), fontsize=9, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout()
    fig.savefig(os.path.join(out, "charts", "power.png"))
    plt.close(fig)
    # offense / defense small multiples
    games = c["stats"]["games"]
    labels = [g["opp"] for g in games]
    for side, picks, fname, title in (("off", [("pf", "Points scored"), ("tot", "Total yards"), ("sacked", "Sacks allowed")], "offense.png", "Offense by game"),
                                      ("def", [("pa", "Points allowed"), ("rush", "Rushing yards allowed"), ("sacks", "Sacks")], "defense.png", "Defense by game")):
        fig, axs = plt.subplots(3, 1, figsize=(6.4, 6.0), dpi=150, sharex=True)
        for ax, (k, lab) in zip(axs, picks):
            vals = [g[side][k] for g in games]
            colors = [NAVY if g["res"].startswith("W") else ORANGE for g in games]
            ax.bar(range(len(vals)), vals, color=colors, width=0.7)
            avg = sum(vals) / len(vals)
            ax.axhline(avg, color="#888", ls="--", lw=1)
            ax.text(-0.45, avg, f"avg {avg:.0f}" if avg >= 10 else f"avg {avg:.1f}", va="center", ha="left", fontsize=8, color="#333",
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#bbb", lw=0.6), zorder=5)
            ax.set_title(lab, loc="left", fontsize=11, color="#111")
            ax.grid(axis="y", color="#eee")
        axs[-1].set_xticks(range(len(labels)))
        axs[-1].set_xticklabels(labels, fontsize=8)
        fig.suptitle(f"{title} (navy = win, orange = loss)", x=0.02, ha="left", fontsize=12, color="#111")
        fig.tight_layout()
        fig.savefig(os.path.join(out, "charts", fname))
        plt.close(fig)
    # chances trend
    ch = c["odds"]["trend"]
    fig, ax = plt.subplots(figsize=(6.4, 2.9), dpi=150)
    xs = range(len(ch))
    ax.plot(xs, [p["playoff"] for p in ch], marker="o", color=NAVY, lw=2.4, label="Make playoffs")
    ax.plot(xs, [p["division"] for p in ch], marker="o", color=ORANGE, lw=2.4, label="Win NFC North")
    for i, p in enumerate(ch):
        ax.annotate(f'{p["playoff"]:.0f}%', (i, p["playoff"]), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8, color=NAVY)
        ax.annotate(f'{p["division"]:.0f}%', (i, p["division"]), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=8, color=ORANGE)
    ax.set_xticks(list(xs))
    ax.set_xticklabels([p["label"] for p in ch], fontsize=8)
    ax.set_ylim(0, 105)
    ax.grid(axis="y", color="#eee")
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(out, "charts", "chances.png"))
    plt.close(fig)


# ---------------------------------------------------------------- EMAIL (compact styles to stay under Gmail's clip size)
LBL = f'font-family:{SANS};font-size:12px;letter-spacing:2px;color:{ORANGE};font-weight:bold;text-transform:uppercase'
SUB = f'font-family:{SANS};font-size:13px;font-weight:bold;color:{NAVY};padding:16px 0 4px;border-bottom:2px solid {NAVY};text-transform:uppercase'
PS = "margin:10px 0 0;font-size:16px;line-height:25px"
SM = f"margin:8px 0 0;font-family:{SANS};font-size:12px;color:#666"
TD = "padding:6px 8px;border-bottom:1px solid #E3DCCF"


def ea(url, text):
    return f'<a href="{e(url)}" style="color:{ORANGE}">{e(text)}</a>' if url else e(text)


def elbl(t):
    return f'<div style="{LBL}">{e(t)}</div>'


def esub(t):
    return f'<div style="{SUB}">{e(t)}</div>'


def ep(t, size=None):
    st = PS if not size else f"margin:10px 0 0;font-size:{size}px;line-height:{round(size*1.55)}px"
    return f'<p style="{st}">{t}</p>'


def esrc(items):
    if not items:
        return ""
    return f'<p style="{SM}">Sources: ' + "; ".join(ea(s.get("url"), s.get("label")) for s in items) + "</p>"


def erow(inner, pad="22px 26px 4px"):
    return f'<tr><td style="padding:{pad}">{inner}</td></tr>\n'


def eul(items):
    return "".join(f'<p style="margin:8px 0 0;font-size:16px;line-height:24px;padding-left:16px;text-indent:-16px"><span style="color:{ORANGE}">&#9679;</span> {x}</p>' for x in items)


def etable(headers, rows, aligns=None):
    aligns = aligns or ["left"] + ["right"] * (len(headers) - 1)
    h = "".join(f'<td align="{a}" style="padding:6px 8px;font-weight:bold">{e(x)}</td>' for x, a in zip(headers, aligns))
    b = "".join("<tr>" + "".join(f'<td align="{a}" style="{TD}">{x}</td>' for x, a in zip(r, aligns)) + "</tr>" for r in rows)
    return (f'<table width="100%" cellpadding="0" cellspacing="0" style="font-family:{SANS};font-size:14px;margin-top:10px">'
            f'<tr style="background:{NAVY};color:#fff">{h}</tr>{b}</table>')


def eimg(cid, alt):
    return f'<img src="cid:{cid}" width="588" alt="{e(alt)}" style="display:block;width:100%;max-width:588px;height:auto;border:0;margin-top:10px">'


def eop(o):
    link = f' {ea(o.get("url"), o.get("link_text", "Read"))}' if o.get("url") else ""
    return ep(f'<b>{e(o["who"])}.</b> {e(o["text"])}{link}')


def two_col(a, b):
    return (f'<table width="100%" cellpadding="0" cellspacing="0"><tr><td width="50%" valign="top" style="padding-right:8px">{a}</td>'
            f'<td width="50%" valign="top" style="padding-left:8px">{b}</td></tr></table>')


def odds_rows(lst):
    return [[e(t), e(o), f"<b>{implied(o):.0f}%</b>"] for t, o in lst]


def build_email(c):
    sb, ov, ng, op = c["scoreboard"], c["overview"], c["next_game"], c["opinions"]
    R = []
    R.append(f'''<tr><td style="padding:20px 26px 12px"><table width="100%" cellpadding="0" cellspacing="0"><tr>
<td width="88" valign="middle"><img src="cid:att0" width="80" alt="Lakefront Gridiron logo" style="display:block;width:80px;height:auto;border:0"></td>
<td valign="middle" style="padding-left:12px"><div style="font-size:36px;line-height:40px;color:{NAVY};font-weight:bold">Lakefront Gridiron</div>
<div style="font-family:{SANS};font-size:13px;color:#555;padding-top:4px">Everything Bears, all season. Issue #{e(c["issue"])} &middot; {e(c["date_label"])}</div></td></tr></table></td></tr>
<tr><td style="background:{NAVY};height:5px;font-size:0;line-height:0">&nbsp;</td></tr><tr><td style="background:{ORANGE};height:6px;font-size:0;line-height:0">&nbsp;</td></tr>
<tr><td style="background:{NAVY};padding:9px 26px;font-family:{SANS};font-size:12px;letter-spacing:2px;color:#fff;font-weight:bold">{e(c["week_label"]).upper()} &middot; {e(c["countdown"]).upper()}</td></tr>''')
    R.append(erow(elbl("The big one") + f'<div style="font-size:30px;line-height:36px;font-weight:bold;color:{NAVY};padding-top:6px">{e(c["headline"])}</div>' + ep(e(c["dek"]), 17)))
    R.append(erow(f'''<table width="100%" cellpadding="0" cellspacing="0" style="background:{NAVY};border-radius:10px;font-family:{SANS};color:#fff"><tr>
<td width="50%" style="padding:16px 10px 16px 18px"><div style="font-size:12px;letter-spacing:2px;color:{ORANGE};font-weight:bold">{e(sb["label"]).upper()}</div>
<div style="font-size:22px;font-weight:bold;padding-top:6px">{e(sb["us"])}</div><div style="font-size:22px;color:#8F9AAB">{e(sb["them"])}</div></td>
<td width="50%" style="padding:16px 18px 16px 10px;font-size:14px;line-height:22px"><b style="color:{ORANGE}">Record:</b> {e(sb["record"])}<br><b style="color:{ORANGE}">Division:</b> {e(sb["division"])}<br>
<b style="color:{ORANGE}">NFC seed:</b> {e(sb["seed"])}<br><b style="color:{ORANGE}">Streak:</b> {e(sb["streak"])}</td></tr>
<tr><td colspan="2" style="padding:10px 18px 14px;font-size:14px;color:#C9CED6;border-top:1px solid #24324D"><b style="color:#fff">Next up:</b> {e(sb["next"]["text"])}</td></tr></table>''', "14px 26px 4px"))
    if c.get("teasers"):
        tz = "".join(f'<p style="margin:8px 0 0;font-size:16px;line-height:24px;padding-left:16px;text-indent:-16px"><span style="color:{ORANGE}">&#9654;</span> {e(t["text"])} '
                     + (f'<a href="{e(c.get("hq_url",""))}#{e(t["tab"])}" style="color:{ORANGE};font-family:{SANS};font-size:13px;font-weight:bold">{e(t.get("cta","See it"))}</a>' if c.get("hq_url") and t.get("tab") else "") + '</p>' for t in c["teasers"])
        R.append(erow(f'<table width="100%" cellpadding="0" cellspacing="0" style="background:{CREAM};border-left:6px solid {ORANGE}"><tr><td style="padding:14px 16px">{elbl("In today\'s issue")}{tz}</td></tr></table>', "14px 26px 0"))
    if c.get("hq_url"):
        R.append(erow(f'<table cellpadding="0" cellspacing="0" align="center"><tr><td style="background:{ORANGE};border-radius:8px"><a href="{e(c["hq_url"])}" style="display:inline-block;padding:12px 22px;font-family:{SANS};font-size:16px;font-weight:bold;color:#fff;text-decoration:none">Open Lakefront Gridiron: charts, odds and everything Bears &#8594;</a></td></tr></table>', "14px 26px 0"))
    inner = elbl("The week and the way forward") + esub("The consensus") + eul([e(x) for x in ov["consensus"]])
    inner += esub("The week in review") + "".join(ep(e(p)) for p in ov["week"])
    inner += esub("What the Bears need to do") + eul([f'<b>{e(x["title"])}</b> {e(x["text"])}' for x in ov["needs"]]) + esrc(ov.get("sources"))
    R.append(erow(inner))
    if c.get("quick_hits"):
        R.append(erow(elbl("Yesterday in short") + "".join(eop(q) for q in c["quick_hits"])))
    # next game
    snap = "".join(f'<b style="color:{NAVY}">{e(s["label"])}:</b> {e(s["value"])}<br>' for s in ng["snapshot"])
    inner = elbl(f'Next game: {ng["title"]}') + f'''<table width="100%" cellpadding="0" cellspacing="0" style="margin-top:10px;background:{CREAM}"><tr>
<td width="104" valign="middle" style="padding:12px"><img src="cid:att1" width="90" alt="Lakefront Gridiron logo" style="display:block;width:90px;height:auto;border:0"></td>
<td style="padding:12px;font-family:{SANS};font-size:14px;line-height:22px">{snap}</td></tr></table>'''
    inner += esub("How to watch") + etable(["", ""], [[f"<b>{e(w['label'])}</b>", e(w["value"])] for w in ng["watch"]], ["left", "left"])
    inner += esub("Line and predictions") + etable(["", ""], [[f"<b>{e(w['label'])}</b>", e(w["value"])] for w in ng["line"]], ["left", "left"])
    inner += eul([f'<b>{e(p["who"])}:</b> {e(p["text"])} {ea(p.get("url"), "Source") if p.get("url") else ""}' for p in ng["picks"]])
    if ng.get("bold"):
        inner += esub("Bold predictions") + eul([e(x) for x in ng["bold"]])
    inner += esub(f'Scouting the {ng.get("opponent", "opponent")}') + eul([e(x) for x in ng["scouting"]])
    inner += esub("Key analysis") + "".join(ep(e(p)) for p in ng["analysis"])
    inner += esub("Keys to a win") + eul([f'<b>{e(k["title"])}</b> {e(k["text"])}' for k in ng["keys"]]) + esrc(ng.get("sources"))
    R.append(erow(inner))
    # coach and players
    coach = "".join(ep(f'{e(x["text"])} {ea(x.get("url"), x.get("link_text", "Watch"))}') for x in c["coach"])
    players = eul([f'<b>{e(p["name"])}:</b> {e(p["text"])}' + (f' {ea(p.get("url"), p.get("link_text", "Watch"))}' if p.get("url") else "") for p in c["players"]])
    R.append(erow(elbl("Coach's corner") + coach + esub("Key player highlights") + players))
    # numbers tiles
    tiles, trs = c["numbers"], ""
    for i in range(0, len(tiles), 3):
        tds = ""
        for j, t in enumerate(tiles[i:i+3]):
            bg, col = (CREAM, NAVY) if t.get("tone") == "good" else (PEACH, ORANGE)
            tds += (f'<td width="33%" align="center" style="background:{bg};padding:12px 4px;{"border-right:4px solid #fff;" if j < 2 else ""}">'
                    f'<div style="font-size:28px;font-weight:bold;color:{col}">{e(t["value"])}</div>'
                    f'<div style="font-family:{SANS};font-size:12px;color:#444;line-height:16px">{e(t["label"])}<br>{e(t.get("sub",""))}</div></td>')
        trs += f"<tr>{tds}</tr>" + ('<tr><td colspan="3" style="height:4px;font-size:0">&nbsp;</td></tr>' if i + 3 < len(tiles) else "")
    R.append(erow(elbl("By the numbers") + f'<table width="100%" cellpadding="0" cellspacing="0" style="margin-top:10px">{trs}</table>'
                  + f'<p style="{SM}">Navy is good news. Orange is a worry. {e(c.get("numbers_note",""))}</p>'))
    # injuries
    inj = c["injuries"]
    rws = []
    for r in inj["rows"]:
        _g, _n = game_status(r)
        rws.append([f'<b>{e(r["player"])}</b> <span style="color:#777;font-size:12px">{e(r["pos"])}</span>' + (f'<br><span style="color:#777;font-size:12px">{e(_n)}</span>' if _n else ""),
                    e(r["injury"]), e(r.get("wed", "-")), e(r.get("thu", "-")), e(r.get("fri", "-")), f"<b>{e(_g)}</b>"])
    inner = elbl("Injury report and practice") + ep(e(inj["note"]), 15)
    inner += etable(["Player", "Injury", "Wed", "Thu", "Fri", "Game status"], rws, ["left", "left", "center", "center", "center", "center"]) + esrc(inj.get("sources"))
    ir = c["ir"]
    inner += esub("Injured reserve") + ep(e(ir["note"]), 15)
    inner += etable(["Player", "Injury", "Expected back"], [[f'<b>{e(r["player"])}</b> <span style="color:#777;font-size:12px">{e(r["pos"])}</span>', e(r["injury"]), e(r["back"])] for r in ir["rows"]], ["left", "left", "left"]) + esrc(ir.get("sources"))
    inner += esub("Roster moves and trade talk") + eul([f'{e(x["text"])} {ea(x.get("url"), "Read") if x.get("url") else ""}' for x in c["roster"]["items"]])
    R.append(erow(inner))
    # opinions
    inner = elbl("Summary of opinions") + ep("The consensus is at the top. Here is who said what.", 15)
    inner += spotlight_email(op)
    for grp, key in (("National", "national"), ("Chicago", "chicago"), ("Podcasts and YouTube shows", "shows")):
        if op.get(key):
            inner += esub(grp) + "".join(eop(o) for o in op[key])
    R.append(erow(inner))
    # rankings and stats
    rk, st = c["rankings"], c["stats"]
    inner = elbl("Rankings and stats") + esub("Power rankings, week to week") + eimg("att2", "Power rankings chart")
    inner += etable(rk["headers"], [[e(x) for x in r] for r in rk["rows"]], ["left"] + ["center"] * (len(rk["headers"]) - 1))
    inner += ep(e(rk.get("after", "")), 15) + esrc(rk.get("sources"))
    inner += esub("Offense by game") + eimg("att3", "Offense by game chart")
    inner += esub("Defense by game") + eimg("att4", "Defense by game chart")
    inner += esub("Season totals and NFL rank") + etable(["", "Total", "Per game", "NFL rank"], [[e(x) for x in r] for r in season_rows(st)]) + f'<p style="{SM}">{e(st["note"])}</p>'
    inner += esub("Offense and defense ranks") + etable(["Date", "Measure", "Offense", "Defense"], [[e(r["date"]), e(r["measure"]), e(r["off"]), e(r["def"])] for r in c["rank_snapshots"]["rows"]], ["left", "left", "center", "center"]) + esrc(c["rank_snapshots"].get("sources"))
    R.append(erow(inner))
    # standings and odds
    s, od = c["standings"], c["odds"]
    div = etable(["NFC North", "W-L"], [[e(r["team"]), e(r["rec"])] for r in s["division"]])
    nfc = etable(["NFC seed", "W-L"], [[f'{e(r["seed"])}. {e(r["team"])}', e(r["rec"])] for r in s["nfc"]])
    inner = elbl("Standings and odds") + two_col(div, nfc) + f'<p style="{SM}">{e(s["note"])}</p>'
    inner += esub("Bears chances") + etable(["", "Chance", "Odds"], [[f'{e(b["label"])} <span style="color:#777;font-size:12px">{e(b["src"])}</span>', f'<b>{pct(b["pct"])}</b>', e(b.get("odds") or fair_odds(b["pct"]))] for b in od["bears"]])
    inner += eimg("att5", "Bears playoff and division chances over time")
    inner += esub("Division chances, all 8 divisions")
    dv = od["divisions"]
    for i in range(0, len(dv), 2):
        cells = [etable([d["name"], "Chance", "Odds"], [[e(t), pct(p), fair_odds(p)] for t, p in d["teams"]]) for d in dv[i:i+2]]
        inner += two_col(*cells) if len(cells) == 2 else cells[0]
    inner += f'<p style="{SM}">{e(od["div_note"])}</p>'
    if od.get("how_to"):
        inner += ep("<b>How to read the odds.</b> " + e(od["how_to"]), 15)
    inner += esub("Odds to win it all") + two_col(etable(["Win the NFC", "Odds", "Chance"], odds_rows(od["nfc"])), etable(["Win the AFC", "Odds", "Chance"], odds_rows(od["afc"])))
    inner += etable(["Win the Super Bowl", "Odds", "Chance"], odds_rows(od["sb"])) + f'<p style="{SM}">{e(od["note"])}</p>' + esrc(od.get("sources"))
    inner += esub("Remaining schedule") + etable(["Date", "Game", "Time (ET)"], [[f'<b style="color:{ORANGE}">{e(g["date"])}</b>', e(g["game"]), e(g["time"])] for g in c["schedule"]["games"]], ["left", "left", "left"])
    inner += ep(e(c["schedule"]["note"]), 15)
    R.append(erow(inner))
    # videos
    def vrows(lst):
        return "".join(f'<tr><td style="padding:7px 0;border-bottom:1px solid #24324D"><a href="{e(v["url"])}" style="color:#fff;font-weight:bold;text-decoration:none">&#9654; {e(v["title"])}</a><br>'
                       f'<span style="color:#C9CED6;font-size:13px">{e(v["channel"])}. {e(v.get("note",""))}</span></td></tr>' for v in lst)
    vl = f'font-family:{SANS};font-size:12px;letter-spacing:2px;color:{ORANGE};font-weight:bold;padding-top:14px'
    extra = ""
    jk = c.get("joniak")
    if jk:
        extra += f'<div style="{vl}">{e(jk.get("title", JK_TITLE)).upper()}</div><table width="100%" cellpadding="0" cellspacing="0">{vrows([{"title": jk.get("link_text", JK_LINK), "url": jk["url"], "channel": jk.get("channel", "Chicago Bears"), "note": jk.get("text", "")}])}</table>'
    for blk in [(c.get("fans") or {}).get(k) for k in ("celebrate", "rivals")]:
        if blk and blk.get("items"):
            extra += f'<div style="{vl}">{e(blk["title"]).upper()}</div><table width="100%" cellpadding="0" cellspacing="0">{vrows(blk["items"])}</table>'
    po = (c.get("fans") or {}).get("posts")
    if po and po.get("items"):
        extra += f'<div style="{vl}">{e(po.get("title", "What fans are saying")).upper()}</div>' + "".join(f'<p style="margin:6px 0 0;color:#C9CED6;font-size:14px"><b style="color:#fff">{e(x["who"])}.</b> {e(x["text"])} <a href="{e(x.get("url", ""))}" style="color:{ORANGE}">See it</a></p>' for x in po["items"] if x.get("url"))
    chans = " &middot; ".join(f'<a href="{e(ch["url"])}" style="color:{ORANGE};font-weight:bold;text-decoration:none">{e(ch["name"])}</a>' for ch in c["channels"] + c.get("more_channels", []))
    R.append(erow(f'''<table width="100%" cellpadding="0" cellspacing="0" style="background:{NAVY};border-radius:10px;font-family:{SANS};font-size:15px;line-height:21px"><tr><td style="padding:16px 18px">
{elbl("Watch: free, no login")}<div style="{vl}">{e(c.get("trending_title", "Most talked about")).upper()}</div><table width="100%" cellpadding="0" cellspacing="0">{vrows(c["trending"])}</table>
<div style="{vl}">SHORT CLIPS</div><table width="100%" cellpadding="0" cellspacing="0">{vrows(c["shorts"])}</table>
<div style="{vl}">MORE TO WATCH</div><table width="100%" cellpadding="0" cellspacing="0">{vrows(c["videos"])}</table>{extra}
<div style="font-size:13px;color:#C9CED6;padding-top:12px;line-height:21px"><b style="color:#fff">Channels:</b> {chans}</div></td></tr></table>'''))
    fun = ""
    if c.get("slobby"):
        sl = c["slobby"]
        fun += ep(f'<b>{e(sl["title"])}.</b> {e(sl["text"])} ' + " &middot; ".join(ea(b["url"], b["text"]) for b in sl.get("buttons", [])))
    if c.get("history"):
        fun += ep(f'<b>{e(c["history"]["title"])}: {e(c["history"]["date"])}.</b> {e(c["history"]["text"])}')
    fun += "".join(ep(f'<b>{e(f["title"])}</b> {e(f["text"])} {ea(f.get("url"), f.get("link_text","More")) if f.get("url") else ""}') for f in c["fun"])
    R.append(erow(elbl("Fun corner") + fun))
    R.append(erow(f'''<table width="100%" cellpadding="0" cellspacing="0" style="background:{ORANGE};border-radius:10px"><tr><td style="padding:16px 18px;color:#fff">
<div style="font-family:{SANS};font-size:12px;letter-spacing:2px;font-weight:bold;color:{NAVY}">BEARS FANS QUESTION OF THE DAY</div>
<p style="font-size:18px;line-height:27px;margin:8px 0 0">{e(c["question"])}</p></td></tr></table>''', "20px 26px 24px"))
    R.append(f'''<tr><td style="background:{NAVY};padding:16px 26px;text-align:center;font-family:{SANS};font-size:12px;line-height:18px;color:#8F9AAB">
An unofficial Bears fan newsletter, put together each day from public reporting linked above. Summaries are our own words.<br>
Not affiliated with the Chicago Bears or the NFL.<br>{("<a href=\""+e(c["hq_url"])+"\" style=\"color:#fff\">Lakefront Gridiron</a> &middot; ") if c.get("hq_url") else ""}<span style="color:{ORANGE};font-weight:bold">BEAR DOWN.</span></td></tr>''')
    return (f'<div style="margin:0;padding:0;background:{PAGE};font-family:Georgia,serif;color:#1B1B1B">'
            f'<table width="100%" cellpadding="0" cellspacing="0" style="background:{PAGE}"><tr><td align="center" style="padding:18px 8px">'
            f'<table width="640" cellpadding="0" cellspacing="0" style="max-width:640px;width:100%;background:#fff">\n' + "".join(R) + "</table></td></tr></table></div>")


def spotlight_email(op):
    sp = op.get("spotlight")
    if not sp:
        return ""
    box = (f'<table width="100%" cellpadding="0" cellspacing="0" style="margin-top:10px;background:{CREAM};border-left:6px solid {NAVY}"><tr><td style="padding:12px 16px">'
           f'<div style="font-family:{SANS};font-size:12px;letter-spacing:2px;color:{NAVY};font-weight:bold">THE TAKE WORTH YOUR TIME</div>'
           f'<p style="margin:6px 0 0;font-size:17px;line-height:26px"><b>{e(sp["who"])}.</b> {e(sp["text"])} {ea(sp.get("url"), "Read")}</p>'
           f'<p style="margin:6px 0 0;font-size:15px;line-height:23px;color:#444"><i>Why it stands out:</i> {e(sp["why"])}</p></td></tr></table>')
    if op.get("interesting"):
        box += esub("Other points worth knowing") + eul([f'{e(x["text"])} {ea(x.get("url"), "Source") if x.get("url") else ""}' for x in op["interesting"]])
    return box


HUDDLE_BTN = "Send yours with the form"
HUDDLE_NOTE = "From Bears fans: score guesses, player props, parlays, game ball picks, live reactions, videos, voice messages and anything else on your mind."
HUDDLE_HOW = ("Use the form below for a score guess or a take. Or text Chris: words, videos and voice messages all work. Replying to the email works too. "
              "New ones go up here with each issue. During games, text your live reactions as they happen.")
HUDDLE_EMPTY = "Nothing yet. Be the first: a score guess, a player prop or parlay you like, a video, or any take."
HUDDLE_GROUPS = [("Live", "Live from the game"), ("Score guess", "Score guesses"), ("Prop", "Player props"), ("Parlay", "Parlays"),
                 ("Game ball", "Game ball picks"), ("Bold call", "Bold calls"), ("Take", "Takes"), ("Shared", "Shared by fans")]


def h_media(x, base):
    """A family video or voice message saved with the artifact (media/...). Relative to the page; base is '' or '../'."""
    m = x.get("media") or {}
    src = str(m.get("src", ""))
    if not src.startswith("media/") or ".." in src:
        return ""
    if m.get("type") == "audio":
        return f'<audio controls preload="none" src="{e(base + src)}" style="display:block;width:100%;margin-top:8px"></audio>'
    return (f'<video controls playsinline preload="metadata" src="{e(base + src)}" '
            f'style="display:block;width:100%;max-width:420px;max-height:520px;margin-top:8px;border-radius:10px;background:#000"></video>')


def share_email(c):
    """The email's Pass it on line. On the site era it links to the Get the email form; content.share_line (plain text) overrides it for one issue."""
    if c.get("share_line"):
        return e(c["share_line"])
    hq = str(c.get("hq_url", "")).rstrip("/")
    if hq.startswith("https://") and "claude.ai" not in hq:
        a, b, z = EMAIL_SHARE_SITE
        return f'{e(a)}<a href="{e(hq)}" style="color:#1B1B1B;text-decoration:underline">{e(b)}</a>{e(z)}'
    return e(EMAIL_SHARE)


def join_form():
    """The Get the email form. It sends nothing itself: the button opens the reader's own email app with the request filled in, subject "Add me"."""
    if KIT_FORM_ID:
        return (f'<form id="kf" class="hf" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post" target="_blank">'
                f'<div class="jf-r"><div><label for="kf-n">First name</label><input id="kf-n" name="fields[first_name]" type="text" maxlength="30" autocomplete="given-name"></div>'
                f'<div><label for="kf-e">Your email</label><input id="kf-e" name="email_address" type="email" maxlength="80" autocomplete="email" required></div></div>'
                f'<button class="btn" type="submit">Get the email</button>'
                f'<p class="src" style="margin:6px 0 0">Then check your email and tap Confirm. If you don\'t see it, look in Promotions or spam. In Gmail, drag it to your main inbox so every issue lands there. You can leave any time.</p></form>')
    return (f'<form id="jf" class="hf" data-to="{e(HUDDLE_EMAIL)}" novalidate>'
            f'<div class="jf-r"><div><label for="jf-n">First name</label><input id="jf-n" type="text" maxlength="30" autocomplete="given-name"></div>'
            f'<div><label for="jf-e">Your email</label><input id="jf-e" type="email" maxlength="80" autocomplete="email"></div></div>'
            f'<button class="btn" type="submit">Get the email</button>'
            f'<p id="jf-m" class="src" role="status" aria-live="polite" style="margin:6px 0 0"></p>'
            f'<p class="src" style="margin:6px 0 0">This opens your email app with the request filled in. Press send there. It is free, and you can leave any time.</p></form>')


def huddle_form(c, hu):
    """The Huddle form (live page only, not the archive copies). It sends nothing itself: the button opens the
    reader's own email app with the message filled in, subject "Huddle", to HUDDLE_EMAIL or content.huddle.email."""
    if hu.get("form") is False:
        return ""
    to = str(hu.get("email") or HUDDLE_EMAIL)
    opp = str((c.get("next_game") or {}).get("opponent") or "Opponent")
    return (f'<div class="card cons"><h3 style="margin-top:0">Send your score guess or your take</h3>'
            f'<form id="hf" class="hf" data-to="{e(to)}" data-opp="{e(opp)}" novalidate>'
            f'<label for="hf-n">First name</label><input id="hf-n" type="text" maxlength="30" autocomplete="given-name">'
            f'<div class="hf-s"><div><label for="hf-b">Bears</label><input id="hf-b" type="number" inputmode="numeric" min="0" max="99"></div>'
            f'<div><label for="hf-o">{e(opp)}</label><input id="hf-o" type="number" inputmode="numeric" min="0" max="99"></div></div>'
            f'<label for="hf-t">Your take (optional)</label><textarea id="hf-t" rows="3" maxlength="600"></textarea>'
            f'<button class="btn" type="submit">Send it by email</button>'
            f'<p id="hf-m" class="src" role="status" aria-live="polite" style="margin:6px 0 0"></p>'
            f'<p class="src" style="margin:6px 0 0">This opens your email app with the message filled in. Press send there. '
            f'It goes to {e(to)} and shows up here with the next issue, first name only.</p></form></div>')


def huddle_email(c):
    """The invite in the question box: what to send to The Huddle, how, and when it goes up."""
    hu = c.get("huddle")
    if not hu:
        return ""
    form = str(hu.get("form_url", ""))
    link = (f' Or use <a href="{e(form)}" style="color:#fff;font-weight:bold">the form</a>.') if form.startswith("https://") else ""
    hq = c.get("hq_url", "")
    return (f'<p style="font-family:{SANS};font-size:14px;line-height:21px;margin:10px 0 0;color:#fff">'
            f'<b>The Huddle, for Bears fans:</b> text Chris your score guess, a player prop or parlay, who gets the game ball, a video, a voice message or any take. '
            f'Replying to this email works too.{link} New ones go up on the <a href="{e(hq)}#huddle" style="color:#fff;font-weight:bold">Huddle tab</a> with each issue. '
            f'During games, text your live reactions.</p>'
            f'<p style="font-family:{SANS};font-size:14px;line-height:21px;margin:10px 0 0;color:#fff">'
            f'<b>Ideas welcome:</b> have an idea for the site or the email? Reply and tell me. The good ones get built, with credit.</p>')


def build_email_short(c, N=None):
    """The daily email (the default). Brief on purpose: the lead and the Bears HQ link come first.
    Order: masthead, welcome note (only while content has "welcome"), headline, button, teasers, family and friends question.
    One inline image: att0 logos/c-bears.png."""
    hq = c.get("hq_url", "")

    def btn(text):
        return (f'<table cellpadding="0" cellspacing="0" style="margin-top:14px"><tr><td style="background:{ORANGE};border-radius:8px">'
                f'<a href="{e(hq)}" style="display:inline-block;padding:13px 24px;font-family:{SANS};font-size:17px;'
                f'font-weight:bold;color:#fff;text-decoration:none">{text} &#8594;</a></td></tr></table>')

    R = []
    R.append(f'<tr><td style="padding:20px 26px 12px"><table width="100%" cellpadding="0" cellspacing="0"><tr>'
             f'<td width="88" valign="middle"><img src="cid:att0" width="80" alt="Lakefront Gridiron logo" style="display:block;width:80px;height:auto;border:0"></td>'
             f'<td valign="middle" style="padding-left:12px"><div style="font-size:36px;line-height:40px;color:{NAVY};font-weight:bold">Lakefront Gridiron</div>'
             f'<div style="font-family:{SANS};font-size:14px;color:{NAVY};font-weight:bold;padding-top:3px">{e(TAGLINE)}</div>'
             f'<div style="font-family:{SANS};font-size:13px;color:#555;padding-top:4px">Chicago Bears &middot; Issue #{e(c["issue"])} &middot; {e(c["date_label"])}</div></td></tr></table></td></tr>'
             f'<tr><td style="background:{NAVY};height:5px;font-size:0;line-height:0">&nbsp;</td></tr><tr><td style="background:{ORANGE};height:6px;font-size:0;line-height:0">&nbsp;</td></tr>'
             f'<tr><td style="background:{NAVY};padding:9px 26px;font-family:{SANS};font-size:12px;letter-spacing:2px;color:#fff;font-weight:bold">{e(c["week_label"]).upper()} &middot; {e(c["countdown"]).upper()}</td></tr>')
    R.append(erow(f'<table width="100%" cellpadding="0" cellspacing="0" style="background:{CREAM};border-left:6px solid {NAVY}"><tr><td style="padding:12px 16px">'
                  f'<p style="margin:0;font-size:16px;line-height:24px;color:#1B1B1B"><b>Pass it on.</b> {share_email(c)}</p></td></tr></table>', "18px 26px 0"))
    w = c.get("welcome")
    if w:
        note = "".join(ep(e(p), 17) for p in w["text"])
        sign = ep(e(w["sign"]), 17) if w.get("sign") else ""
        R.append(erow(elbl(w["title"]) + note + sign))
    lead = elbl("Today") + f'<div style="font-size:28px;line-height:34px;font-weight:bold;color:{NAVY};padding-top:6px">{e(c["headline"])}</div>' + ep(e(c["dek"]), 17)
    lead += btn(EMAIL_BTN)
    R.append(erow(lead))
    tz = "".join(f'<p style="margin:8px 0 0;font-size:16px;line-height:24px;padding-left:16px;text-indent:-16px"><span style="color:{ORANGE}">&#9654;</span> '
                 f'<a href="{e(hq)}#{e(t["tab"])}" style="color:#1B1B1B;text-decoration:underline">{e(t["text"])}</a></p>' for t in c["teasers"])
    R.append(erow(f'<table width="100%" cellpadding="0" cellspacing="0" style="background:{CREAM};border-left:6px solid {ORANGE}"><tr><td style="padding:14px 16px">'
                  f'{elbl("Worth a click today")}{tz}{new_line_email(c, N)}</td></tr></table>', "18px 26px 4px"))
    R.append(erow(f'<table width="100%" cellpadding="0" cellspacing="0" style="background:{ORANGE};border-radius:10px"><tr><td style="background:{ORANGE};padding:16px 18px;color:#fff">'
                  f'<div style="font-family:{SANS};font-size:12px;letter-spacing:2px;font-weight:bold;color:{NAVY}">BEARS FANS QUESTION OF THE DAY</div>'
                  f'<p style="font-size:18px;line-height:27px;margin:8px 0 0;color:#fff">{e(c["question"])}</p>{huddle_email(c)}</td></tr></table>', "18px 26px 24px"))
    R.append(f'<tr><td style="background:{NAVY};padding:16px 26px;text-align:center;font-family:{SANS};font-size:12px;line-height:18px;color:#8F9AAB">'
             f'<span style="color:#fff">{e(INBOX_TIP)}</span><br><br>'
             f'An unofficial Bears fan newsletter. Sources are linked on <a href="{e(hq)}" style="color:#fff">Lakefront Gridiron</a>. '
             f'Not affiliated with the Chicago Bears or the NFL.<br>'
             f'<span style="color:{ORANGE};font-weight:bold">BEAR DOWN.</span></td></tr>')
    return (f'<div style="margin:0;padding:0;background:{PAGE};font-family:Georgia,serif;color:#1B1B1B">'
            f'<table width="100%" cellpadding="0" cellspacing="0" style="background:{PAGE}"><tr><td align="center" style="padding:18px 8px">'
            f'<table width="640" cellpadding="0" cellspacing="0" style="max-width:640px;width:100%;background:#fff">\n' + "".join(R) + "</table></td></tr></table></div>")


# ---------------------------------------------------------------- HQ PAGE
WORDMARK = ('<h1 class="wm"><b>Lakefront</b> <span class="wr" aria-hidden="true"><i></i>'
            '<svg viewBox="0 0 100 100"><polygon points="50.0,4.0 59.2,34.1 89.8,27.0 68.4,50.0 89.8,73.0 59.2,65.9 50.0,96.0 40.8,65.9 10.2,73.0 31.6,50.0 10.2,27.0 40.8,34.1" fill="#E8702A"/></svg><i></i></span>'
            '<b class="w2">Gridiron</b></h1>')
CSS = """
/* VOICE: a game-day program for family and friends; confident, warm, quick to scan
   IDEA: the Bears' own gameday program, tabbed like sections of a sports page
   PICTURE: the Lakefront Gridiron Lake Effect mark on a navy band with stripes and the live scoreboard
   COLOUR and TYPE: navy field, orange accent, warm paper; Oswald headings, Source Serif body
   LAYOUT: sticky tab row, one section per tab, cards and charts that stack on phones */
:root{color-scheme:light dark;--bg:light-dark(#F3EFE7,#0A101C);--card:light-dark(#FFFFFF,#121B2C);--ink:light-dark(#17181B,#E9ECF2);
--mute:light-dark(#5E6066,#9AA4B5);--line:light-dark(#E2DACB,#243149);--navy:#0F2740;--orange:#BE4C0C;--otext:light-dark(#B4470A,#F08A4B);--onavy:#F08A4B;--tile:light-dark(#F4EFE6,#18233A);--warn:light-dark(#FBEAE3,#2A1A14);--grid:light-dark(#ECE6DA,#1E2A40);--win:light-dark(#0F2740,#AFC3E6)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 'Source Serif 4',Georgia,serif;overflow-x:clip}
a{color:var(--otext)}
.top{background:var(--navy);color:#fff;padding:clamp(18px,3vw,30px) max(5vw,16px) 0}
.brand{display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.brand img{width:clamp(64px,9vw,92px);height:auto;border-radius:20%;box-shadow:0 0 0 2px #4A8FB8}
.brand h1{font:700 clamp(32px,5vw,50px)/1.05 Oswald,Impact,sans-serif;margin:0;letter-spacing:.5px}
.brand p{margin:4px 0 0;color:#C9CED6;font:15px/1.4 Inter,Arial,sans-serif}
.brand .tagl{margin:0 0 3px;color:#fff;font:600 clamp(15px,1.7vw,18px)/1.2 Oswald,Impact,sans-serif;letter-spacing:.4px;text-transform:uppercase}
.tk{border-left:5px solid var(--orange)}.tk .tkk,.pbp .tkk{font:700 12px/1.4 Inter,Arial,sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:var(--otext)}.tk p{margin:8px 0}.rate{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:10px}.rate button{font:600 15px Inter,Arial,sans-serif;padding:7px 14px;border-radius:20px;border:1px solid #ccc;background:#fff;cursor:pointer}.pbp .mo{padding:10px 0;border-top:1px solid rgba(128,128,128,.25)}.pbp .mo:first-child{border-top:0}.pbp .clk{font:700 13px Inter,Arial,sans-serif;color:var(--otext)}.pbp .md{display:inline-block;font:700 11px Inter,Arial,sans-serif;text-transform:uppercase;letter-spacing:1px;padding:2px 8px;border-radius:10px;background:rgba(90,169,221,.18);margin-left:6px}.gus img{width:110px;border-radius:14px;float:left;margin:0 12px 8px 0}.fv{border-left:5px solid #5AA9DD}.fv .fvk{font:700 12px/1.4 Inter,Arial,sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:var(--otext)}.fv blockquote{margin:6px 0 6px;font:700 clamp(20px,2.6vw,26px)/1.25 Oswald,Impact,sans-serif}.fv p{margin:4px 0 0}
.pm{margin:0 0 10px;font:600 15px/1.45 Inter,Arial,sans-serif}
.vid .crowd{display:block;margin-top:7px;padding-top:7px;border-top:1px dashed rgba(255,255,255,.3);font:13px/1.45 Inter,Arial,sans-serif;color:#E6EAF0}.vid .crowd b{color:var(--onavy)}
.wd{display:inline-block;margin:3px 6px 3px 0;padding:6px 10px;border-radius:999px;border:1px solid var(--line);font:600 13px/1 Inter,Arial,sans-serif}.wd i{font-style:normal;color:var(--mute);margin-left:5px}
.mb{height:8px;max-width:420px;background:var(--line);border-radius:4px;overflow:hidden;margin:6px 0 2px}.mb i{display:block;height:100%;background:#5AA9DD}
.brand h1.wm{display:inline-flex;flex-direction:column;flex:none;margin:0;font:700 clamp(27px,4.2vw,42px)/.98 Oswald,Impact,sans-serif;letter-spacing:0;text-transform:uppercase;color:#fff}
.wm b{display:block;font-weight:700}.wm .w2{font-size:1.1258em}
.wm .wr{display:flex;align-items:center;gap:.14em;height:.34em;margin:.03em 0 .05em}.wm .wr i{flex:1;height:max(3px,.07em);background:#5AA9DD}.wm .wr i:last-child{flex:0 0 .34em}.wm .wr svg{width:.44em;height:.44em;flex:none;display:block}
.cd{margin-left:auto;text-align:right;font:600 14px/1.3 Inter,Arial,sans-serif;color:#C9CED6}.cd b{display:block;font:700 34px/1 Oswald,Impact,sans-serif;color:#fff}
.score{margin-top:16px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border-top:1px solid #24324D}
.score>div{padding:14px 0}.score .big{font:700 30px/1.1 Oswald,Impact,sans-serif}.score .lose{color:#8F9AAB}
.score dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:2px 10px;font:15px/1.5 Inter,Arial,sans-serif}.score dt{color:var(--otext);font-weight:700}.score dd{margin:0}
.next{grid-column:1/-1;border-top:1px solid #24324D;font:15px/1.5 Inter,Arial,sans-serif;color:#C9CED6}.next b{color:#fff}
.stripes{height:14px;background:linear-gradient(var(--navy) 0 4px,var(--orange) 4px 10px,#fff 10px 12px,var(--navy) 12px)}
nav{position:sticky;top:0;z-index:5;background:var(--navy);display:flex;overflow-x:auto;gap:2px;padding:0 max(5vw,16px)}
nav a{flex:none;color:#C9CED6;text-decoration:none;font:600 15px/1 Inter,Arial,sans-serif;padding:14px 12px;border-bottom:3px solid transparent}
nav a.on,nav a:hover{color:#fff;border-bottom-color:var(--orange)}nav a:focus-visible{outline:2px solid var(--orange);outline-offset:-2px}
main{max-width:1100px;margin:0 auto;padding:clamp(20px,3vw,40px) max(4vw,14px) 60px}
section{display:none}section.on{display:block}
h2{font:700 clamp(26px,3.4vw,36px)/1.1 Oswald,Impact,sans-serif;margin:0 0 6px}
h3{font:700 20px/1.2 Oswald,Impact,sans-serif;margin:26px 0 8px;text-transform:uppercase;letter-spacing:.5px;color:var(--otext)}
.dek{color:var(--mute);margin:0 0 18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:14px 0}
.cons{border-left:6px solid var(--orange)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px}
.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.tile{background:var(--tile);border-radius:12px;padding:14px;text-align:center}.tile.bad{background:var(--warn)}
.tile b{display:block;font:700 34px/1.1 Oswald,Impact,sans-serif}.tile.bad b{color:var(--otext)}.tile span{font:13px/1.4 Inter,Arial,sans-serif;color:var(--mute)}
ul.k{list-style:none;padding:0;margin:8px 0}ul.k li{padding:7px 0 7px 22px;position:relative;border-bottom:1px solid var(--line)}ul.k li:last-child{border-bottom:0}
ul.k li:before{content:"";position:absolute;left:2px;top:16px;width:9px;height:9px;border-radius:50%;background:var(--orange)}
.dvw{margin:8px 0 14px}
.opv{display:block;max-width:360px;margin:8px 0 2px;border-radius:10px;overflow:hidden}
.pill{display:inline-block;margin:2px 4px 2px 0;padding:2px 10px;border-radius:999px;background:var(--tile);border:1px solid var(--line);color:var(--ink);text-decoration:none;font:600 13px/1.5 Inter,Arial,sans-serif;white-space:nowrap;vertical-align:baseline}
.pill:hover,.pill:focus-visible{border-color:var(--orange);color:var(--otext)}
.etile{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:84px;margin:0;padding:14px;border:0;border-radius:10px;background:linear-gradient(135deg,#1A2B48,#0F2740);box-shadow:inset 0 0 0 1px #2B3D5C;color:#fff;font:700 15px/1.3 Inter,Arial,sans-serif;cursor:pointer;text-align:left}
.etile .ep{display:inline-flex;flex:none;width:46px;height:34px;border-radius:9px;background:var(--orange);align-items:center;justify-content:center;font-size:16px}
.etile small{display:block;font:500 12px/1.4 Inter,Arial,sans-serif;opacity:.8;margin-top:2px}
.etile:hover .ep,.etile:focus-visible .ep{background:#fff;color:var(--orange)}.etile:focus-visible{outline:3px solid var(--orange);outline-offset:-3px}
.vid.yt>.etile{border-radius:0;min-height:120px}
.eframe{margin:0 auto;background:#000;border-radius:10px;overflow:hidden}.eframe.tall,.eframe.post{max-width:340px}.opv .eframe{margin:0}
.eframe iframe{display:block;width:100%;border:0;background:#fff}.eframe.tall iframe{aspect-ratio:9/16}.eframe.post iframe{height:560px}.eframe.wide iframe{aspect-ratio:16/9}
.eopen{display:block;padding:6px 10px;background:var(--navy);color:#fff;font:600 13px/1.4 Inter,Arial,sans-serif;text-align:center}.vid .eopen{display:none}
.op{padding:10px 0;border-bottom:1px solid var(--line)}.op:last-child{border-bottom:0}
table{width:100%;border-collapse:collapse;font:15px/1.4 Inter,Arial,sans-serif}
th{background:var(--navy);color:#fff;text-align:left;padding:8px 10px;font-weight:600}
td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}td.n,th.n{text-align:right;white-space:nowrap}
.src{font:13px/1.5 Inter,Arial,sans-serif;color:var(--mute);margin-top:8px}
.srcs summary{cursor:pointer;display:inline-block;padding:3px 0;font-weight:600;list-style:none}.srcs summary::-webkit-details-marker{display:none}
.srcs summary::after{content:" +";font-weight:700;color:var(--otext)}.srcs[open] summary::after{content:" −"}.srcs[open] summary{margin-bottom:2px}
.vids{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:12px}
.vid{display:block;background:var(--navy);color:#fff;text-decoration:none;border-radius:12px;padding:14px 16px;min-height:92px;position:relative}
.vid strong{display:block;font:600 16px/1.35 Inter,Arial,sans-serif}.vid span{font:13px/1.4 Inter,Arial,sans-serif;color:#C9CED6}.vid:hover{outline:3px solid var(--orange)}
.vid.yt{padding:0 0 12px;overflow:hidden}.vid.yt>strong,.vid.yt>span{display:block;padding:0 16px}.vid.yt>span.vact{display:flex}.vid.yt>strong{margin-top:12px}.vid.yt>i{top:auto;bottom:10px}
.thumb{display:block;position:relative;width:100%;aspect-ratio:16/9;border:0;padding:0;margin:0;background:#000;cursor:pointer}
.thumb img,.thumb iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0}
.play[hidden],.thumb img[hidden]{display:none}.tnote{position:absolute;left:0;right:0;bottom:0;padding:6px 10px;background:rgba(11,22,42,.85);color:#fff;font:600 13px/1.4 Inter,Arial,sans-serif;text-align:center}.play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:44px;border-radius:12px;background:var(--orange);color:#fff;font:700 20px/1 Inter,Arial,sans-serif;display:flex;align-items:center;justify-content:center}
.thumb:hover .play,.thumb:focus-visible .play{background:#fff;color:var(--orange)}.thumb:focus-visible{outline:3px solid var(--orange);outline-offset:-3px}
.vact{display:flex;gap:16px;align-items:center;margin-top:8px}.vact a,.vact button{font:600 13px/1.4 Inter,Arial,sans-serif;color:#fff;text-decoration:underline;background:none;border:0;padding:0;cursor:pointer}
.vid.yt.jk{border-radius:12px;max-width:560px;margin-top:8px}.vid.yt.jk .vact{padding:0 16px}
.vid i+strong{padding-right:28px}.vid i{position:absolute;top:10px;right:12px;font:700 22px/1 Oswald,Impact,sans-serif;color:var(--onavy);font-style:normal}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips a{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:9px 14px;text-decoration:none;font:600 14px/1 Inter,Arial,sans-serif}
.ng{display:flex;gap:16px;align-items:center;flex-wrap:wrap}.ng img{width:120px;height:auto}
.q{background:var(--orange);color:#fff;border-radius:14px;padding:18px 20px;font-size:19px}
.arch a{display:block;margin:6px 0}.arch .archwk{margin:16px 0 4px;font-size:15px}.arch .archwk:first-child{margin-top:0}
.fig{position:relative;height:300px}.fig svg{position:absolute;inset:0;width:100%;height:100%}
.fig.tall{height:340px}
.tog{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}
.tog button{font:600 14px/1 Inter,Arial,sans-serif;padding:10px 12px;min-height:40px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.tog button[aria-pressed=true]{background:var(--win);color:var(--card);border-color:var(--win)}.tog button:focus-visible{outline:2px solid var(--orange)}
.legend{display:flex;flex-wrap:wrap;gap:14px;font:13px/1.4 Inter,Arial,sans-serif;color:var(--mute)}.legend i{display:inline-block;width:14px;height:4px;border-radius:2px;margin-right:6px;vertical-align:middle}
.bar{display:grid;grid-template-columns:minmax(0,7.2em) minmax(0,1fr) 4em 2.8em;gap:8px;align-items:center;font:14px/1.3 Inter,Arial,sans-serif;padding:4px 0}
.bar div{height:14px;border-radius:7px;background:var(--grid)}.bar div i{display:block;height:100%;border-radius:7px;background:var(--win)}.bar em{font-style:normal;text-align:right;color:var(--mute)}.bar.me div i{background:var(--orange)}.bar b{text-align:right}
.big3{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}.big3 div{background:var(--tile);border-radius:12px;padding:14px;text-align:center}
.big3 b{display:block;font:700 36px/1.1 Oswald,Impact,sans-serif;color:var(--otext)}.big3 em{display:block;font:600 16px/1.5 Inter,Arial,sans-serif;font-style:normal}.big3 span{font:13px/1.4 Inter,Arial,sans-serif;color:var(--mute)}
.spot{border-left:6px solid var(--win)}.gd{border:2px solid var(--orange)}
.fig .gl{stroke:var(--grid)}.fig .ax{fill:var(--ink);font:12px Inter,Arial,sans-serif}
.rs{display:grid;grid-template-columns:minmax(0,11em) minmax(0,1fr) 5.6em 7.2em;gap:10px;align-items:center;font:14px/1.3 Inter,Arial,sans-serif;padding:8px 0;border-bottom:1px solid var(--line)}
.rs b{text-align:right}.rs em{font-style:normal;color:var(--mute);text-align:right}
.rs-h{border-bottom:0;padding:14px 0 2px}.rs-h>span{font-weight:700;color:var(--otext);text-transform:uppercase;letter-spacing:.5px}
.rs-ends{display:flex;justify-content:space-between;color:var(--mute);font-size:12px}
.rs-t{position:relative;height:8px;border-radius:4px;background:var(--grid)}
.rs-t i{position:absolute;top:-6px;width:20px;height:20px;margin-left:-10px;border-radius:50%;background:var(--mute);border:3px solid var(--card)}
.rs-t i.t1{background:var(--win)}.rs-t i.t3{background:var(--orange)}
.rkline{font:15px/1.4 Inter,Arial,sans-serif;margin:2px 0 8px;min-height:28px}.rkline b{font:700 22px/1 Oswald,Impact,sans-serif;color:var(--otext)}
.tog button small{font-weight:400;opacity:.75;margin-left:6px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:12px}
.fact{background:var(--tile);border-radius:12px;padding:14px 16px}.fact b{display:block;font:700 24px/1.15 Oswald,Impact,sans-serif;color:var(--otext);margin-bottom:4px}.fact span{font-size:15px;line-height:1.45}
details.tr{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}
details.tr summary{cursor:pointer;font:600 16px/1.4 Inter,Arial,sans-serif}details.tr p{margin:8px 0 0}
.btn{display:inline-block;background:var(--orange);color:#fff;text-decoration:none;font:700 15px/1 Inter,Arial,sans-serif;padding:12px 16px;border-radius:8px;margin:6px 8px 4px 0}
mark.nw{display:inline-block;background:var(--orange);color:#fff;font:700 11px/1 Inter,Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:3px 6px;border-radius:4px;vertical-align:.14em;margin-right:4px}
h3 mark.nw{margin:0 0 0 8px;vertical-align:.3em}
.tile mark.nw,.fact mark.nw{display:block;width:max-content;margin:0 0 6px}.tile mark.nw{margin:0 auto 6px}
.card>mark.nw:first-child{margin-bottom:8px}
.nd{display:inline-block;min-width:18px;margin-left:6px;padding:3px 5px;border-radius:9px;background:var(--orange);color:#fff;font:700 11px/1 Inter,Arial,sans-serif;text-align:center;vertical-align:.1em}
.newbar{margin:0 0 18px;font:14px/1.7 Inter,Arial,sans-serif;color:var(--mute)}.newbar b{color:var(--ink)}
.newbar a{color:var(--ink);white-space:nowrap}
.brand img{width:clamp(48px,7vw,72px)}.brand h1{font-size:clamp(26px,4.4vw,44px)}.brand p{font-size:13px}
.acts{margin-left:auto;display:flex;gap:8px;flex-wrap:wrap}.acts .btn{margin:0;border:0;cursor:pointer}
.btn.ghost{background:transparent;box-shadow:inset 0 0 0 2px #4A8FB8;color:#fff}
.btn.ahs{flex-basis:100%!important;padding:10px 18px;font-size:14px}.btn.ahs[hidden]{display:none}.joinp ol{margin:8px 0 0;padding-left:22px}.joinp li{margin:4px 0}.joinp{background:var(--card);color:var(--ink);border-radius:12px;padding:14px 16px;margin:14px 0 0;font:15px/1.5 Inter,Arial,sans-serif}.joinp[hidden]{display:none}
.strip{display:flex;flex-wrap:wrap;gap:4px 18px;margin-top:12px;padding:10px 0 12px;border-top:1px solid #24324D;font:14px/1.4 Inter,Arial,sans-serif;color:#C9CED6}
.strip .cd{margin:0;text-align:left;font:inherit;color:#fff}.strip .cd b{display:inline;font:700 14px/1.4 Inter,Arial,sans-serif;color:var(--onavy)}
.sub{display:none;gap:8px;flex-wrap:wrap;margin:0 0 16px}.sub.on{display:flex}
.sub a{font:600 14px/1 Inter,Arial,sans-serif;color:var(--ink);text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:9px 13px;background:var(--card)}.sub a.on{border-color:var(--orange);color:var(--otext)}
section{scroll-margin-top:56px}section.nx{margin-top:36px;padding-top:10px;border-top:3px solid var(--line)}
.rd{margin:0;padding-left:20px}.rd li{margin:7px 0}.note summary{cursor:pointer}.note[open] summary{margin-bottom:8px}.ngs{border-left:5px solid var(--orange)}.xpl{margin-top:8px}.xpt td{vertical-align:top}.xpt td:nth-child(2),.xpt td:nth-child(3),.xpt th:nth-child(2),.xpt th:nth-child(3){white-space:nowrap}
.gdw{margin:16px 0 6px;font:700 13px/1 Inter,Arial,sans-serif;letter-spacing:1px;text-transform:uppercase;color:var(--otext)}
.gd .vids{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.gd .vid strong{font-size:14px}.gd li{padding-top:6px;padding-bottom:6px}
@media(max-width:520px){nav{padding:0 4px;justify-content:space-between}nav a{padding:14px 6px;font:600 15px/1 Oswald,Impact,sans-serif}nav .nd{min-width:6px;width:6px;height:6px;padding:0;margin-left:2px;font-size:0;vertical-align:.5em}.acts{margin-left:0;width:100%}.acts .btn{flex:1;text-align:center}}
footer{text-align:center;color:var(--mute);font:13px/1.6 Inter,Arial,sans-serif;padding:24px 16px 40px}footer img{width:64px;height:auto;border-radius:20%}footer .soc{display:inline-block;margin:10px 0 6px}footer .soc .pill{margin:3px 3px}
.scroll{overflow-x:auto}
.hf label{display:block;font:600 14px/1.4 Inter,Arial,sans-serif;margin:10px 0 4px}
.hf input,.hf textarea{box-sizing:border-box;width:100%;max-width:420px;font:16px/1.4 Inter,Arial,sans-serif;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}
.hf textarea{max-width:640px;display:block}.hf input:focus-visible,.hf textarea:focus-visible,.hf button:focus-visible{outline:2px solid var(--orange);outline-offset:1px}
.jf-r{display:flex;gap:12px;flex-wrap:wrap}.jf-r div{flex:1 1 220px;max-width:420px}.hf-s{display:flex;gap:12px}.hf-s div{flex:0 1 130px}.hf button{border:0;cursor:pointer;margin-top:14px}
@media(max-width:600px){.score{grid-template-columns:1fr}table{font-size:13px}.cd{margin-left:0;text-align:left}.fig{height:260px}
.rs{grid-template-columns:minmax(0,1fr) auto auto}.rs-t,.rs-ends{grid-column:1/-1;grid-row:2}.rs-h b,.rs-h em{display:none}.bar{grid-template-columns:minmax(0,6em) minmax(0,1fr) 3.6em 2.6em}
.stack tr:first-child{display:none}.stack tr{display:grid;padding:8px 0;border-bottom:1px solid var(--line)}.stack td,.stack td.n{border:0;padding:2px 0 2px 6.5em;text-align:left;white-space:normal}
.stack td::before{content:attr(data-l);float:left;width:6em;margin-left:-6.5em;color:var(--mute);font-weight:600}}
@media(prefers-reduced-motion:no-preference){section.on{animation:in .25s ease-out}@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1}}}
"""

TABS = [("today", "Today"), ("pulse", "Fan Pulse"), ("huddle", "The Huddle"), ("opinions", "Opinions"), ("pressers", "Press conferences"), ("injuries", "Injuries"), ("next-game", "Next game"), ("stats", "Rankings & stats"),
        ("standings", "Standings & odds"), ("videos", "Videos & photos"), ("fans", "Fan reactions"), ("fun", "Fun"), ("archive", "Archive"), ("about", "About")]
# v9.0: the tab bar shows these groups; each holds one or more of the sections above, in this order.
GROUPS = [("today", "Today", ["today"]), ("game", "Game", ["next-game", "injuries"]), ("news", "News", ["opinions", "pressers"]),
          ("watch", "Watch", ["videos"]), ("stats", "Stats", ["stats", "standings"]), ("fans", "Fans", ["pulse", "huddle", "fans"]),
          ("more", "More", ["fun", "archive", "about"])]
GOATCOUNTER = ""   # the site's GoatCounter code (the part before .goatcounter.com). Empty means no visitor counter.
GA_TAG = "GTM-PCNRM3PN"   # Google tag for the Analytics property "Lakefront Gridiron" (account "Chris Wilson Sites"). Empty means no Google Analytics.
GA_ID = "G-SYJ4YRKTQ3"    # the property's Measurement ID. For the record only: Google's tag above already carries it.
PRIVACY_LINE = ("Privacy: this site uses Google Analytics, which sets cookies, to count visits and see which pages get read. "
                "Videos and posts you play on this site load from YouTube, TikTok, X or Facebook, which may set their own cookies. "
                "If you sign up, your email goes to Kit, the service that sends the newsletter, and is used to send it to you. Every email has an unsubscribe link.")
KIT_FORM_ID = "10279464"   # the Kit form that "Get the email" posts to. Empty means the older form that opens the reader's email app.
JOIN_LINE = "Free. One stop for Bears news, injuries, odds, video and what fans are saying, three times a week and on game days."
INBOX_TIP = "Found this under Promotions in Gmail? Drag it to your main inbox and say yes when Gmail asks. The next one will land there."
CROWD_SHOW_RECEPTION = True   # Chris, Dec 4: show it. True also shows crowd.show_line, how the comments took the show itself, under each video
TAGLINE = "By Bears fans, for Bears fans."   # shown under the wordmark, in the email masthead and in About
HOW_MADE = "How it is made: put together with AI help and curated by Chris, a Bears fan. Ray, Dee, Gus, Dibs and Poppy are AI characters with AI voices. See something wrong? Write to hello@lakefrontgridiron.com."
ORIGIN = ("It started as a daily email for family and friends who are die-hard Bears fans, so they had one stop for all their Bears content. Now it is for any Bears fan. "
          "The site has no takes of its own. It finds the best Bears coverage, and it shows what fans are saying.")
CREDITS = [("Ethan", "the opponent's injury report and injured reserve beside the Bears', the sack leaders for both teams, the opponent's strengths and weaknesses and stats, and roster moves and team news from the Bears' own site")]

HOME_PANEL = ('<div id="homep" class="joinp" hidden><b>Put Lakefront Gridiron on your home screen.</b> It opens like an app. Free, nothing to download.'
              '<ol class="ios" hidden><li>Open this page in Safari. From an email or Facebook, choose Open in Safari first.</li>'
              '<li>Tap the Share button, the square with the arrow. If you do not see it, tap the three dots, then Share.</li>'
              '<li>Scroll down and tap Add to Home Screen, then Add.</li></ol>'
              '<ol class="droid" hidden><li>Open this page in Chrome.</li><li>Tap the three dots at the top right.</li>'
              '<li>Tap Add to home screen, then Install or Add.</li></ol></div>')
JS9 = r"""{
const hb=document.getElementById('b-home'),hp=document.getElementById('homep');
const alone=window.navigator.standalone===true||matchMedia('(display-mode: standalone)').matches;
const ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1),droid=/Android/.test(ua);
if(hb&&hp&&!alone&&(ios||droid)){hb.hidden=false;hp.querySelector(ios?'.ios':'.droid').hidden=false;let ask=null;
 window.addEventListener('beforeinstallprompt',ev=>{ev.preventDefault();ask=ev});
 window.addEventListener('appinstalled',()=>{hb.hidden=true;hp.hidden=true});
 hb.addEventListener('click',async()=>{if(ask){const a=ask;ask=null;a.prompt();return}
  hp.hidden=!hp.hidden;hb.setAttribute('aria-expanded',String(!hp.hidden));if(!hp.hidden)hp.scrollIntoView({block:'nearest'})})}
if(alone){let away=0;document.addEventListener('visibilitychange',()=>{if(document.hidden)away=Date.now();else if(away&&Date.now()-away>18e5)location.reload()})}
const jp=document.getElementById('joinp'),jb=document.getElementById('b-join');
const openJoin=()=>{if(!jp)return;jp.hidden=false;jp.scrollIntoView({block:'center'});const i=jp.querySelector('input');if(i)i.focus()};
if(jb&&jp)jb.addEventListener('click',()=>{if(jp.hidden)openJoin();else jp.hidden=true});
document.querySelectorAll('.js-join').forEach(a=>a.addEventListener('click',ev=>{ev.preventDefault();openJoin()}));
if(location.hash==='#join')openJoin();
const sb=document.getElementById('b-share');
if(sb)sb.addEventListener('click',async()=>{const u=sb.dataset.url||location.href.split('#')[0];
 try{if(navigator.share){await navigator.share({title:'Lakefront Gridiron',text:sb.dataset.text||'',url:u});return}}catch(er){if(er&&er.name==='AbortError')return}
 try{await navigator.clipboard.writeText(u);sb.textContent='Link copied'}catch(er){sb.textContent=u.replace('https://','')}
 setTimeout(()=>{sb.textContent='Share'},2600)});
}"""

JS = r"""{
const D=JSON.parse(document.getElementById('d').textContent);
const tabs=[...document.querySelectorAll('nav a')],secs=[...document.querySelectorAll('section')],subs=[...document.querySelectorAll('.sub')];
const draws=[];let firstShow=true;
function show(){let h=(location.hash||'#today').slice(1);let s=secs.find(x=>x.id===h);if(!s){h='today';s=secs.find(x=>x.id===h)}
const g=s.dataset.g,first=secs.find(x=>x.dataset.g===g);
secs.forEach(x=>x.classList.toggle('on',x.dataset.g===g));
subs.forEach(x=>{x.classList.toggle('on',x.dataset.g===g);x.querySelectorAll('a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+h))});
tabs.forEach(t=>t.classList.toggle('on',t.dataset.g===g));draws.forEach(f=>f());
const st=document.querySelector('.stripes'),nv={offsetTop:st?st.offsetTop+st.offsetHeight:0},deep=firstShow&&h!=='today'&&location.hash.length>1;
if(s!==first){s.scrollIntoView();setTimeout(()=>s.scrollIntoView(),400)}else if(deep||(!firstShow&&window.scrollY>nv.offsetTop)){window.scrollTo(0,nv.offsetTop);if(deep)setTimeout(()=>window.scrollTo(0,nv.offsetTop),400)}
if(!firstShow&&window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:'/'+h,title:h});
if(!firstShow&&window.gtag)window.gtag('event','page_view',{page_title:'Lakefront Gridiron: '+h,page_location:location.href});firstShow=false;}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
const ord=n=>n+((n%100>=10&&n%100<=20)?'th':({1:'st',2:'nd',3:'rd'}[n%10]||'th'));
// 'win' is the navy series: it follows the page theme so it stays visible in dark mode
const COLS=['#BE4C0C','win','#7A8CA8','#D9A441','#4E8F6B'],cv=c=>c==='win'?'var(--win)':c;
function line(el,labels,series,o){const draw=()=>{const W=el.clientWidth,H=el.clientHeight;if(!W)return;
 const m={l:40,r:14,t:14,b:34},iw=W-m.l-m.r,ih=H-m.t-m.b;
 const pad=22,x=i=>m.l+pad+(labels.length<2?(iw-2*pad)/2:i*(iw-2*pad)/(labels.length-1)),y=v=>m.t+(o.invert?(v-o.min)/(o.max-o.min):(o.max-v)/(o.max-o.min))*ih;
 let s='';o.ticks.forEach(t=>{s+=`<line class="gl" x1="${m.l}" x2="${W-m.r}" y1="${y(t)}" y2="${y(t)}"/><text class="ax" x="${m.l-8}" y="${y(t)+4}" text-anchor="end">${t}${o.suf||''}</text>`});
 labels.forEach((l,i)=>{if(W<520&&labels.length>6&&i%2)return;s+=`<text class="ax" x="${x(i)}" y="${H-10}" text-anchor="middle">${esc(l)}</text>`});
 series.forEach((se,k)=>{const c=cv(se.color||COLS[k%COLS.length]);let p='';se.vals.forEach((v,i)=>{if(v==null)return;p+=(p?'L':'M')+x(i)+','+y(v)});
  s+=`<path d="${p}" fill="none" style="stroke:${c}" stroke-width="${k?2:3}" stroke-linejoin="round"/>`;
  se.vals.forEach((v,i)=>{if(v==null)return;s+=`<circle cx="${x(i)}" cy="${y(v)}" r="4" style="fill:${c}"><title>${esc(se.name)}: ${v}${o.suf||''} (${esc(labels[i])})</title></circle>`;
   if(o.labels)s+=`<text x="${x(i)}" y="${y(v)-9}" text-anchor="middle" font-size="12" font-weight="700" style="fill:${c}" font-family="Inter,Arial">${v}${o.suf||''}</text>`})});
 el.querySelector('svg').innerHTML=s};new ResizeObserver(draw).observe(el);draws.push(draw);draw()}
function bars(el,games,key,side){const W=el.clientWidth,H=el.clientHeight;if(!W)return;
 const m={l:40,r:14,t:22,b:34},iw=W-m.l-m.r,ih=H-m.t-m.b;
 const vals=games.map(g=>g[side][key]),mx=Math.max(1,...vals)*1.15,bw=iw/vals.length,avg=vals.reduce((a,b)=>a+b,0)/vals.length;
 const y=v=>m.t+ih-(v/mx)*ih;let s='';[0,mx/2,mx].forEach(t=>{s+=`<line class="gl" x1="${m.l}" x2="${W-m.r}" y1="${y(t)}" y2="${y(t)}"/><text class="ax" x="${m.l-8}" y="${y(t)+4}" text-anchor="end">${Math.round(t)}</text>`});
 games.forEach((g,i)=>{const v=vals[i],c=g.res[0]=='W'?'var(--win)':'#BE4C0C',bx=m.l+i*bw+bw*.15;
  s+=`<rect x="${bx}" y="${y(v)}" width="${bw*.7}" height="${ih-(y(v)-m.t)}" rx="3" style="fill:${c}"><title>${esc(g.opp)} (${esc(g.res)}): ${v}</title></rect>`;
  if(W>=520||i%2==0)s+=`<text class="ax" x="${bx+bw*.35}" y="${H-10}" text-anchor="middle" style="font-size:11px">${esc(g.opp)}</text>`;
  if(W>=520)s+=`<text class="ax" x="${bx+bw*.35}" y="${y(v)-5}" text-anchor="middle" style="font-size:11px">${v}</text>`});
 s+=`<line x1="${m.l}" x2="${W-m.r}" y1="${y(avg)}" y2="${y(avg)}" stroke="#888" stroke-dasharray="5 4"/><rect x="${W-m.r-62}" y="${y(avg)-20}" width="60" height="18" rx="4" fill="#fff" stroke="#bbb"/><text x="${W-m.r-32}" y="${y(avg)-7}" text-anchor="middle" font-size="12" fill="#222" font-family="Inter,Arial">avg ${avg.toFixed(avg<10?1:0)}</text>`;
 el.querySelector('svg').innerHTML=s}
// power rankings
const ph=D.power_history;line(document.getElementById('f-power'),ph.weeks.map(w=>'Wk '+w),Object.entries(ph.series).map(([n,v])=>({name:n,vals:v})),{invert:true,min:1,max:16,ticks:[1,4,8,12,16]});
// chances
const tr=D.odds.trend;line(document.getElementById('f-chance'),tr.map(p=>p.label),[{name:'Make playoffs',vals:tr.map(p=>p.playoff),color:'win'},{name:'Win NFC North',vals:tr.map(p=>p.division),color:'#BE4C0C'}],{min:0,max:100,ticks:[0,25,50,75,100],suf:'%',labels:true});
// offense and defense toggles, with the NFL rank and per-game number for the chosen measure
[['off','f-off'],['def','f-def']].forEach(([side,id])=>{const el=document.getElementById(id),box=document.getElementById(id+'-t'),rl=document.getElementById(id+'-r');let cur=box.querySelector('button').dataset.k;
 const rank=()=>{const r=((D.stats.ranks||{})[side]||{})[cur];rl.innerHTML=r?`<b>${ord(r.rank)}${r.tie?' (tie)':''}</b> in the NFL &middot; <b>${esc(r.pg)}</b> a game`:''};
 const run=()=>{bars(el,D.stats.games,cur,side);rank()};draws.push(run);new ResizeObserver(run).observe(el);
 box.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;cur=b.dataset.k;box.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));run()});run()});
// live countdown to kickoff
const cd=document.querySelector('.cd b');if(cd&&D.kickoff){const k=new Date(D.kickoff),t=()=>{const ms=k-Date.now();if(isNaN(ms))return;if(ms<=0){cd.textContent='Game day';return}
 const d=Math.floor(ms/864e5),h=Math.floor(ms%864e5/36e5),mi=Math.floor(ms%36e5/6e4);cd.textContent=d>0?d+(d==1?' day ':' days ')+h+' hr':h+' hr '+mi+' min'};t();setInterval(t,60000)}
// YouTube videos play on the page. Pressing a thumbnail swaps it for YouTube's own player; starting one stops any other.
// If YouTube says the owner blocks playback on other sites, the card says so and the next press opens YouTube.
const ytStop=()=>document.querySelectorAll('.thumb.on').forEach(t=>{t.classList.remove('on');const f=t.querySelector('iframe');if(f)f.remove();t.querySelector('img').hidden=false;t.querySelector('.play').hidden=false});
const ytUrl=t=>'https://www.youtube.com/watch?v='+t.dataset.yt+(t.dataset.start?'&t='+t.dataset.start+'s':'');
const ytPlay=t=>{ytStop();const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+t.dataset.yt+'?autoplay=1&rel=0&playsinline=1&enablejsapi=1'+(t.dataset.start?'&start='+t.dataset.start:'')+'&origin='+encodeURIComponent(location.origin);f.title=t.getAttribute('aria-label').replace('Play here: ','');
 f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';
 f.addEventListener('load',()=>{try{f.contentWindow.postMessage('{"event":"listening","id":"lg","channel":"widget"}','*')}catch(e){}});
 t.querySelector('img').hidden=true;t.querySelector('.play').hidden=true;t.appendChild(f);t.classList.add('on')};
addEventListener('message',ev=>{if(!/(^|\.)youtube(-nocookie)?\.com$/.test(ev.origin.replace(/^https:\/\//,'')))return;let d;try{d=JSON.parse(ev.data)}catch(e){return}
 if(d&&d.event==='onError'&&[100,101,150,153].includes(d.info)){const t=document.querySelector('button.thumb.on');if(!t)return;ytStop();t.dataset.out='1';
  if(!t.querySelector('.tnote')){const n=document.createElement('span');n.className='tnote';n.textContent='This one only plays on YouTube. Press to open it there.';t.appendChild(n)}}});
document.addEventListener('click',ev=>{const t=ev.target.closest('button.thumb');if(t){if(t.dataset.out){open(ytUrl(t),'_blank','noopener')}else if(!t.classList.contains('on'))ytPlay(t);return}
 const n=ev.target.closest('.vnext');if(n){const all=[...n.closest('.vids').querySelectorAll('.vid.yt')].filter(v=>v.querySelector('button.thumb:not([data-out])')),i=all.indexOf(n.closest('.vid.yt')),nx=all[(i+1)%all.length];
  if(nx){ytPlay(nx.querySelector('button.thumb'));nx.scrollIntoView({behavior:'smooth',block:'center'})}}});
addEventListener('hashchange',ytStop);
document.addEventListener('click',ev=>{const r=ev.target.closest('.js-rate');if(r){const w=r.closest('.rate'),k='lg-rate-'+w.dataset.id;let done=null;try{done=localStorage.getItem(k)}catch(x){}if(!done){if(window.gtag)window.gtag('event',w.dataset.ev||'take_rating',{rating:r.dataset.v,take_id:w.dataset.id});try{localStorage.setItem(k,r.dataset.v)}catch(x){}}w.querySelectorAll('button').forEach(b=>b.remove());w.querySelector('span').innerHTML='<b>Thanks for the vote.</b>';return}const j=ev.target.closest('.js-hsend');if(j){ev.preventDefault();const h=document.getElementById('hsend');if(h)h.scrollIntoView({behavior:'smooth',block:'start'});return}
 const t=ev.target.closest('button.etile');if(!t)return;const d=document.createElement('div');d.className='eframe '+(t.classList.contains('tall')?'tall':t.classList.contains('post')?'post':'wide');
 const f=document.createElement('iframe');f.src=t.dataset.src;f.title=t.getAttribute('aria-label');f.allow='autoplay; encrypted-media; fullscreen; picture-in-picture';f.setAttribute('allowfullscreen','');d.appendChild(f);
 const a=document.createElement('a');a.href=t.dataset.href;a.target='_blank';a.rel='noopener';a.className='eopen';a.textContent='Open on '+t.dataset.name;d.appendChild(a);t.replaceWith(d)});
// Get the email form: builds a request in the reader's own email app. The page sends nothing itself.
const jf=document.getElementById('jf');if(jf){const g=i=>document.getElementById(i),m=g('jf-m');jf.addEventListener('submit',ev=>{ev.preventDefault();
 const n=g('jf-n').value.trim(),em=g('jf-e').value.trim();
 if(!n){m.textContent='Add your first name.';g('jf-n').focus();return}
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){m.textContent='Add your email address.';g('jf-e').focus();return}
 m.textContent='Your email app should open now. Press send there.';
 location.href='mailto:'+jf.dataset.to+'?subject='+encodeURIComponent('Add me')+'&body='+encodeURIComponent('Please add me to the Lakefront Gridiron email list.\nName: '+n+'\nEmail: '+em)})}
// Huddle form: builds an email in the reader's own email app. The page sends nothing itself.
const hf=document.getElementById('hf');if(hf){const g=i=>document.getElementById(i),m=g('hf-m');hf.addEventListener('submit',ev=>{ev.preventDefault();
 const n=g('hf-n').value.trim(),b=g('hf-b').value.trim(),o=g('hf-o').value.trim(),t=g('hf-t').value.trim(),opp=hf.dataset.opp;
 if(!n){m.textContent='Add your first name.';g('hf-n').focus();return}
 if((b===''||o==='')&&!t){m.textContent='Add a score for both teams, or a take.';return}
 if((b==='')!==(o==='')){m.textContent='Add a score for both teams.';return}
 const L=['Name: '+n];if(b!=='')L.push('Score guess: Bears '+b+', '+opp+' '+o);if(t)L.push('Take: '+t);
 m.textContent='Your email app should open now. Press send there.';
 location.href='mailto:'+hf.dataset.to+'?subject=Huddle&body='+encodeURIComponent(L.join('\n'))})}
addEventListener('hashchange',()=>{show();scrollTo({top:document.querySelector('nav').offsetTop})});show();
}"""


def h_src(items):
    if not items:
        return ""
    return (f'<details class="src srcs"><summary>Sources ({len(items)})</summary><div>' + src_links(items) + "</div></details>")


def src_links(items):
    return "; ".join(f'<a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["label"])}</a>' if s.get("url") else e(s["label"]) for s in items)


# Which section each top-level content key belongs to, for the list of sources in About (v10.4).
SRC_GROUPS = [("Today", ["feature", "overview", "rooting", "quick_hits", "consensus", "gameday"]),
              ("Fan Pulse", ["fan_pulse", "fan_pbp"]), ("Instant take", ["take"]), ("The Last Honk", ["gus"]), ("The Huddle", ["huddle"]),
              ("Next game", ["next_game"]), ("Injuries and roster", ["injuries", "ir", "roster"]),
              ("Opinions", ["opinions", "coach"]), ("Press conferences", ["pressers"]),
              ("Rankings and stats", ["rankings", "nerd", "stats", "rank_snapshots", "leaders", "numbers", "players", "power_history"]),
              ("Standings and odds", ["standings", "odds", "schedule"]),
              ("Videos", ["videos", "trending", "fresh", "shorts", "qb", "joniak", "replay", "week_picks", "daily_video", "photos"]),
              ("Fan reactions", ["fans"]), ("Fun", ["slobby", "history", "facts", "fun", "trivia"])]


def sources_index(c):
    """Every source in the issue, grouped by section, with repeats dropped. Returns [(section, [items])]."""
    where = {k: name for name, keys in SRC_GROUPS for k in keys}
    groups, seen = {}, {}

    def walk(o, top, sub=""):
        if isinstance(o, dict):
            for k, v in o.items():
                t = top or k
                if k in ("sources", "sw_sources") and isinstance(v, list):
                    name = "Injuries and roster" if (t == "next_game" and sub in ("opp_injuries", "opp_ir")) else where.get(t, "Other")
                    for it in v:
                        if isinstance(it, dict) and it.get("label"):
                            key = it.get("url") or it["label"]
                            if key not in seen.setdefault(name, set()):
                                seen[name].add(key)
                                groups.setdefault(name, []).append(it)
                else:
                    walk(v, t, sub if top else "")
                    if top is None:
                        continue
        elif isinstance(o, list):
            for v in o:
                walk(v, top, sub)

    for k, v in c.items():
        if isinstance(v, dict):
            for k2, v2 in v.items():
                if k2 in ("sources", "sw_sources") and isinstance(v2, list):
                    walk({k2: v2}, k, "")
                else:
                    walk(v2, k, k2)
        elif isinstance(v, list):
            walk(v, k, "")
    order = [name for name, _ in SRC_GROUPS] + ["Other"]
    return [(name, groups[name]) for name in order if groups.get(name)]


OUTLETS = {"espn.com": "ESPN", "nfl.com": "NFL.com", "chicagobears.com": "Bears.com", "sports.yahoo.com": "Yahoo Sports", "yahoo.com": "Yahoo",
           "chicago.suntimes.com": "Sun-Times", "suntimes.com": "Sun-Times", "chicagotribune.com": "Tribune", "nytimes.com": "The Athletic", "theathletic.com": "The Athletic",
           "cbssports.com": "CBS Sports", "cbsnews.com": "CBS News", "foxsports.com": "FOX Sports", "nbcsports.com": "NBC Sports", "nbcsportschicago.com": "NBC Sports Chicago",
           "si.com": "Sports Illustrated", "teamrankings.com": "TeamRankings", "athlonsports.com": "Athlon Sports", "heavy.com": "Heavy", "covers.com": "Covers",
           "wruf.com": "WRUF", "capitolfax.com": "Capitol Fax", "clutchpoints.com": "ClutchPoints", "atozsports.com": "A to Z Sports", "en.wikipedia.org": "Wikipedia",
           "bleacherreport.com": "Bleacher Report", "jaguars.com": "Jaguars.com", "sharpfootballanalysis.com": "Sharp Football", "windycitygridiron.com": "Windy City Gridiron",
           "ftnfantasy.com": "FTN", "vegasinsider.com": "VegasInsider", "bleachernation.com": "Bleacher Nation", "pff.com": "PFF", "theringer.com": "The Ringer",
           "usatoday.com": "USA Today", "bearswire.usatoday.com": "Bears Wire", "profootballtalk.nbcsports.com": "ProFootballTalk", "audacy.com": "The Score", "670thescore.com": "The Score",
           "facebook.com": "Facebook", "x.com": "X", "twitter.com": "X", "tiktok.com": "TikTok", "instagram.com": "Instagram", "youtube.com": "YouTube", "youtu.be": "YouTube",
           "pro-football-reference.com": "Pro Football Reference", "predictionmarketspicks.com": "Prediction Markets Picks", "nflplayoffpass.com": "NFL Playoff Pass", "apnews.com": "AP", "dailyherald.com": "Daily Herald", "marqueesportsnetwork.com": "Marquee",
           "shawlocal.com": "Shaw Local", "sportsbookreview.com": "Sportsbook Review", "blackandteal.com": "Black and Teal", "weather.gov": "National Weather Service", "abc7chicago.com": "ABC7 Chicago", "nflweather.com": "NFLWeather", "lakefrontgridiron.com": "Lakefront Gridiron", "espn.co.uk": "ESPN", "espn.go.com": "ESPN", "wgntv.com": "WGN", "nbcchicago.com": "NBC Chicago", "fox32chicago.com": "FOX 32 Chicago", "chgo.com": "CHGO", "allchgo.com": "CHGO", "247sports.com": "247Sports", "sportingnews.com": "The Sporting News", "profootballnetwork.com": "Pro Football Network", "rotowire.com": "RotoWire", "actionnetwork.com": "Action Network", "jacksonville.com": "Florida Times-Union", "sportsmockery.com": "Sports Mockery", "dabearsblog.com": "Da Bears Blog", "nextgenstats.nfl.com": "Next Gen Stats", "kalshi.com": "Kalshi", "dimers.com": "Dimers", "on3.com": "On3", "sbnation.com": "SB Nation", "thescore.com": "theScore"}
GENERIC_LINK_WORDS = ("read", "source", "more", "see it", "watch", "link", "article", "story")


def outlet(url):
    """A short name for the site a link goes to: from OUTLETS, or the site's own name from its address."""
    from urllib.parse import urlparse
    host = urlparse(str(url)).netloc.lower().split(":")[0]
    host = host[4:] if host.startswith("www.") else host
    for h in (host, ".".join(host.split(".")[-2:])):
        if h in OUTLETS:
            return OUTLETS[h]
    parts = host.split(".")
    core = parts[-2] if len(parts) > 1 else host
    if len(parts) > 2 and core in ("co", "com", "org", "net", "gov", "ac"):   # espn.co.uk is ESPN, not "Co" (v10.5)
        core = parts[-3]
    return core[:1].upper() + core[1:] if core else "Link"


def embed_of(url):
    """(site name, address of its own player, shape) for a TikTok video, an X post or a Facebook reel, video or post; None for anything else.
    The player comes from the site itself and loads only when the reader presses the tile. Nothing is copied."""
    import re
    from urllib.parse import quote
    u = str(url)
    m = re.search(r"tiktok\.com/@[^/]+/video/(\d+)", u)
    if m:
        return ("TikTok", f"https://www.tiktok.com/embed/v2/{m.group(1)}", "tall")
    m = re.search(r"(?:twitter|x)\.com/[^/]+/status/(\d+)", u)
    if m:
        return ("X", f"https://platform.twitter.com/embed/Tweet.html?id={m.group(1)}&dnt=true", "post")
    if re.search(r"facebook\.com/reel/\d+", u):
        return ("Facebook", "https://www.facebook.com/plugins/video.php?href=" + quote(u, safe="") + "&show_text=false", "tall")
    if re.search(r"facebook\.com/(?:watch/?\?v=\d+|[^/]+/videos/\d+)", u):
        return ("Facebook", "https://www.facebook.com/plugins/video.php?href=" + quote(u, safe="") + "&show_text=false", "wide")
    if re.search(r"facebook\.com/(?:[^/]+/posts/|story\.php\?|permalink\.php\?)", u):
        return ("Facebook", "https://www.facebook.com/plugins/post.php?href=" + quote(u, safe="") + "&show_text=true&width=350", "post")
    return None


def h_etile(url, title, label=None):
    """A tile for a TikTok, X or Facebook link. Pressing it loads that site's own player in place. label, when given, names the post on the tile."""
    em = embed_of(url)
    if not em:
        return ""
    name, src, shape = em
    words = f'<span>{e(label)}<small>{e(name)}: tap to show it here</small></span>' if label else f'<span>{e(name)}: tap to show it here</span>'
    return (f'<button type="button" class="etile {shape}" data-src="{e(src)}" data-href="{e(url)}" data-name="{e(name)}" aria-label="Show it here, from {e(name)}: {e(title)}">'
            f'<span class="ep" aria-hidden="true">&#9654;</span>{words}</button>')


# The Lakefront Gridiron social accounts (v11.4). X is left out while that account is suspended (RUN_RULES section 19).
SOCIALS = [("YouTube", "https://www.youtube.com/@lakefrontgridiron"),
           ("Facebook", "https://www.facebook.com/lakefrontgridiron"),
           ("Instagram", "https://www.instagram.com/lakefrontgridiron/"),
           ("TikTok", "https://www.tiktok.com/@lakefrontgridiron"),
           ("Threads", "https://www.threads.com/@lakefrontgridiron"),
           ("Bluesky", "https://bsky.app/profile/lakefrontgridiron.bsky.social")]


def h_social():
    """The social links as small text buttons (v11.4)."""
    return "".join(f'<a class="pill" href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in SOCIALS)


def h_pill(url, text):
    """A small button for a link that cannot be a thumbnail. A bare word like Read or Source is replaced by the outlet's name."""
    t = str(text).strip()
    label = outlet(url) if t.lower() in GENERIC_LINK_WORDS else t
    return f'<a class="pill" href="{e(url)}" target="_blank" rel="noopener">{e(label)}<span aria-hidden="true"> &#8599;</span></a>'


def h_link(url, text, title=None):
    """An inline link, shown with as little link text as possible: a YouTube video is a small thumbnail that plays on the page (v9.4),
    a TikTok, X or Facebook post is a tile that loads on the page when pressed, and anything else is a small button (v9.5)."""
    if not url:
        return ""
    if yt_id(url):
        return f'<span class="opv">{h_thumb(url, title or text)}</span>'
    if embed_of(url):
        t = str(text).strip()
        plain = t.lower() in GENERIC_LINK_WORDS or t.lower().startswith(("see it", "watch", "read"))
        return f'<span class="opv">{h_etile(url, title or text, None if plain else t[:1].upper() + t[1:])}</span>'
    return h_pill(url, text)


def h_ul(items):
    return '<ul class="k">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


GAME_WORDS = ("Out", "Doubtful", "Questionable", "Inactive", "Active")


def game_status(r):
    """v10.6: the official game status for an injury row, and the note left over. Returns (game, note)."""
    import re as _re
    st = str(r.get("status", "") or "").strip()
    g = str(r.get("game", "") or "").strip()
    m = _re.match(r"^(%s)\b[.:,;]?\s*" % "|".join(GAME_WORDS), st)
    nm = _re.match(r"^No game status[^.]*\.?\s*", st, _re.I)
    if not g:
        if m:
            g = m.group(1)
        elif nm:
            g = "-"
        elif st.lower().startswith("reported"):
            g = "Not out yet"
        else:
            g = "-"
    note = st
    if m and m.group(1).lower() == g.lower():
        note = st[m.end():]
    elif nm and g == "-":
        note = st[nm.end():]
    return g, note.strip()


def inj_row(r, tag=""):
    """v10.6: one injury report row for the page: Player (with the note under it), Injury, Wed, Thu, Fri, Game status."""
    g, note = game_status(r)
    who = f"{tag}<b>{e(r['player'])}</b> <span class=src>{e(r['pos'])}</span>" + (f'<br><span class="src">{e(note)}</span>' if note else "")
    return [who, e(r["injury"]), e(r.get("wed", "-")), e(r.get("thu", "-")), e(r.get("fri", "-")), f"<b>{e(g)}</b>"]


INJ_HEAD = ["Player", "Injury", "Wed", "Thu", "Fri", "Game status"]


def h_table(headers, rows, num_from=1, cls=""):
    th = "".join(f'<th{" class=n" if i >= num_from else ""}>{e(h)}</th>' for i, h in enumerate(headers))
    tr = "".join("<tr>" + "".join(f'<td{" class=n" if i >= num_from else ""} data-l="{e(headers[i])}">{x}</td>' for i, x in enumerate(r)) + "</tr>" for r in rows)
    return f'<table class="{cls}"><tr>{th}</tr>{tr}</table>'


def expert_tally(ng):
    """Counts the expert score picks for the next game (v10.2). Returns None when there are none.
    A row counts when it names who picked and which team wins. The average uses only rows that give both scores."""
    rows = [r for r in ((ng.get("experts") or {}).get("rows") or []) if r.get("who") and r.get("winner")]
    if not rows:
        return None
    opp = str(ng.get("opponent") or "opponent")
    n = len(rows)
    us = sum(1 for r in rows if str(r["winner"]).strip().lower() == "bears")
    if us * 2 > n:
        line = f"{us} of {n} pick the Bears."
    elif us * 2 < n:
        line = f"{n - us} of {n} pick the {opp}."
    else:
        line = f"Split: {us} pick the Bears and {n - us} pick the {opp}."
    sc = [r for r in rows if isinstance(r.get("bears"), (int, float)) and isinstance(r.get("opp"), (int, float))]
    avg = ""
    if len(sc) >= 3:
        b, o = round(sum(r["bears"] for r in sc) / len(sc)), round(sum(r["opp"] for r in sc) / len(sc))
        avg = f"Average score: Bears {b}, {opp} {o}."
    return {"rows": rows, "n": n, "us": us, "line": line, "avg": avg, "scored": len(sc), "opp": opp}


def h_bars(lst, me="Bears"):
    """Top-10 lists: team, bar, regular odds, percent chance."""
    mx = max(implied(o) for _, o in lst)
    out = ""
    for t, o in lst:
        cls = "bar me" if t == me else "bar"
        out += (f'<div class="{cls}"><span>{e(t)}</span><div><i style="width:{implied(o) / mx * 100:.0f}%"></i></div>'
                f'<em>{e(o)}</em><b>{implied(o):.0f}%</b></div>')
    return out


def yt_id(url):
    """The 11-character video id from a YouTube link (watch, youtu.be, shorts, live or embed), or "" for anything else."""
    import re
    m = re.search(r"(?:youtube\.com/(?:watch\?(?:[^#]*&)?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})", str(url))
    return m.group(1) if m else ""


def yt_here(v):
    """False when a video is known not to play on other sites: content sets embed false, or the channel is the NFL's own (the NFL blocks playback off YouTube)."""
    import re
    return bool(yt_id(v.get("url", ""))) and v.get("embed") is not False and not re.match(r"\s*NFL\b", str(v.get("channel", "")))


def h_thumb(url, title, here=True):
    """A YouTube thumbnail that turns into the player when pressed. Both load from YouTube; nothing is copied.
    With here False the thumbnail is a plain link that opens YouTube in a new tab."""
    vid = yt_id(url)
    if not vid:
        return ""
    if not here:
        return (f'<a class="thumb" href="{e(url)}" target="_blank" rel="noopener" aria-label="Watch on YouTube: {e(title)}">'
                f'<img loading="lazy" src="https://i.ytimg.com/vi/{e(vid)}/hqdefault.jpg" alt=""><span class="play">&#9654;</span><span class="tnote">Plays on YouTube</span></a>')
    import re
    m = re.search(r"[?&#](?:t|start)=(\d+)s?\b", str(url))
    st = f' data-start="{int(m.group(1))}"' if m else ""
    return (f'<button type="button" class="thumb" data-yt="{e(vid)}"{st} aria-label="Play here: {e(title)}">'
            f'<img loading="lazy" src="https://i.ytimg.com/vi/{e(vid)}/hqdefault.jpg" alt=""><span class="play">&#9654;</span></button>')


def h_crowd(v):
    """The Crowd read under a video: what the comments under it said, from v["crowd"] = {n, line, pushback, show_line}."""
    cr = v.get("crowd") or {}
    if not cr.get("line"):
        return ""
    n = f' ({e(cr["n"])} comments read)' if cr.get("n") else ""
    pb = f' <b>Pushback:</b> {e(cr["pushback"])}' if cr.get("pushback") else ""
    sh = f' <b>On the show:</b> {e(cr["show_line"])}' if (CROWD_SHOW_RECEPTION and cr.get("show_line")) else ""
    return f'<span class="crowd"><b>Crowd read</b>{n}: {e(cr["line"])}{pb}{sh}</span>'


def fe_video(fe, c):
    """v11.2: the video Chris's pick is about, inside its card, once Today's video has moved on to another one.
    feature.video = {title, channel, url, note}. While Today's video is the same video, it shows only once, under the card."""
    fv = fe.get("video") or {}
    if not fv.get("url"):
        return ""
    dv = c.get("daily_video") or {}
    if not c.get("gameday") and yt_id(dv.get("url", "")) and yt_id(dv.get("url", "")) == yt_id(fv["url"]):
        return ""
    return h_vids([{k: fv[k] for k in ("title", "channel", "url", "note", "embed") if k in fv}])


def h_vids(lst, numbered=False, tag=None):
    out = ""
    for i, v in enumerate(lst):
        num = f"<i>{i + 1}</i>" if numbered else ""
        head = f'{num}<strong>{tag(v) if tag else ""}&#9654; {e(v["title"])}</strong><span>{e(v["channel"])}. {e(v.get("note", ""))}</span>{h_crowd(v)}'
        th = h_thumb(v["url"], v["title"], yt_here(v))
        nxt = '<button type="button" class="vnext">Next video &#9654;</button>' if yt_here(v) and sum(1 for x in lst if yt_here(x)) > 1 else ""
        if th:
            out += (f'<div class="vid yt">{th}{head}<span class="vact">{nxt}'
                    f'<a href="{e(v["url"])}" target="_blank" rel="noopener">Watch on YouTube</a></span></div>')
        elif embed_of(v["url"]):
            out += (f'<div class="vid yt">{h_etile(v["url"], v["title"])}{head}<span class="vact">'
                    f'<a href="{e(v["url"])}" target="_blank" rel="noopener">Open on {e(embed_of(v["url"])[0])}</a></span></div>')
        else:
            out += f'<a class="vid" href="{e(v["url"])}" target="_blank" rel="noopener">{head}</a>'
    return f'<div class="vids">{out}</div>'


def h_rankstrip(st):
    """One row per toggle measure: where the Bears sit from 1st to 32nd, with the per-game number."""
    rk = st.get("ranks")
    if not rk:
        return ""
    out = ""
    for side, keys, title in (("off", OFF, "Offense"), ("def", DEF, "Defense")):
        out += f'<div class="rs rs-h"><span>{title}</span><div class="rs-ends"><span>1st</span><span>32nd</span></div><b></b><em></em></div>'
        for k, lab in keys:
            r = rk.get(side, {}).get(k)
            if not r:
                continue
            tier = "t1" if r["rank"] <= 10 else ("t3" if r["rank"] >= 23 else "t2")
            out += (f'<div class="rs"><span>{e(lab)}</span><div class="rs-t"><i class="{tier}" style="left:{(r["rank"] - 1) / 31 * 100:.1f}%"></i></div>'
                    f'<b>{rank_text(r)}</b><em>{e(r["pg"])} a game</em></div>')
    return out


def build_hq(c, L="logos/", N=None):
    sb, ov, ng, op, s, rk, od, st = c["scoreboard"], c["overview"], c["next_game"], c["opinions"], c["standings"], c["rankings"], c["odds"], c["stats"]
    ranks = st.get("ranks", {})
    N = N or NewTags(c)
    T, vt = N.tag, (lambda path: (lambda v: N.tag(path, v)))

    def S(path):
        return N.tag(path, _dig(c, path), "sec")

    # ---- Today
    tiles = "".join(f'<div class="tile{"" if t.get("tone") == "good" else " bad"}">{T("numbers", t, "row")}<b>{e(t["value"])}</b><span>{e(t["label"])}<br>{e(t.get("sub", ""))}</span></div>' for t in c["numbers"])
    qh = "".join(f'<div class="op">{T("quick_hits", q)}<b>{e(q["who"])}.</b> {e(q["text"])} {h_link(q.get("url"), q.get("link_text", "Read"), q["who"])}</div>' for q in c.get("quick_hits", []))
    rooting = ""
    rt = c.get("rooting")
    if rt:
        rrows = [[f"{T('rooting.rows', r, 'row')}<b>{e(r['game'])}</b> <span class=src>{e(r['time'])}</span>", f"<b>{e(r['root'])}</b>", e(r["why"])] for r in rt["rows"]]
        rooting = (f'<h3>{e(rt["title"])}</h3><p class="dek">{e(rt["note"])}</p><div class="card">'
                   + h_table(["Game", "Root for", "Why"], rrows, 9, "stack") + h_src(rt.get("sources")) + "</div>")
    gd = c.get("gameday")
    gameday = ""
    if gd:
        links = " ".join(f'<a class="btn" href="{e(b["url"])}" target="_blank" rel="noopener">{e(b["text"])}</a>' for b in gd.get("buttons", []))
        shows = ""
        for when in dict.fromkeys(x.get("when", "") for x in gd.get("shows", [])):
            shows += (f'<h4 class="gdw">{e(when)}</h4>' if when else "") + h_vids([x for x in gd.get("shows", []) if x.get("when", "") == when])
        tvs = (f'<h4 class="gdw">On TV and radio</h4>' + h_ul([e(x) for x in gd["tv"]])) if gd.get("tv") else ""
        gameday = (f'<div class="card gd"><h3 style="margin-top:0">{e(gd["title"])}</h3><p class="src" style="margin-top:0">Updated {e(gd.get("updated", ""))}</p>'
                   + h_ul([e(x) for x in gd.get("lines", [])]) + tvs + shows + links + h_src(gd.get("sources")) + "</div>")
    # ---- Fan Pulse (v9.9): what Bears fans and the next opponent's fans are saying, read from social posts. The Fan voice card on Today comes from it.
    fp = c.get("fan_pulse")
    pulse, fanvoice = "", ""
    if fp:
        def _themes(path, blk):
            out = ""
            for x in blk.get("themes", []):
                ttl = str(x.get("title", "")).strip()
                if ttl and not ttl.endswith((".", "?", "!")):
                    ttl += "."
                out += (f'<div class="op">{T(path, x, "row")}<b>{e(ttl)}</b> {e(x.get("text", ""))}'
                        + "".join(" " + h_link(k["url"], k.get("text", "See it"), ttl) for k in x.get("links", []) if k.get("url")) + "</div>")
            return f'<div class="card">{out}</div>' if out else ""
        q = fp.get("quote") or {}
        qcard = ""
        if q.get("text"):
            qlink = (" " + h_pill(q["url"], q.get("link_text", "See the post"))) if q.get("url") else ""
            qcard = (f'<div class="card fv"><span class="fvk">Fan voice{S("fan_pulse.quote")}</span><blockquote>&ldquo;{e(q["text"])}&rdquo;</blockquote>'
                     f'<p class="src">{e(q.get("who", "A Bears fan"))}.{qlink}</p>')
        pulse = f'<h2>{e(fp.get("title", "Fan Pulse"))}</h2><p class="dek">{e(fp.get("note", ""))}</p>' + (qcard + "</div>" if qcard else "")
        for key, path in (("bears", "fan_pulse.bears.themes"), ("opp", "fan_pulse.opp.themes")):
            blk = fp.get(key)
            if blk and blk.get("themes"):
                pulse += (f'<h3>{e(blk.get("title", ""))}</h3>' + (f'<p class="pm">{e(blk["mood"])}</p>' if blk.get("mood") else "")
                          + (f'<p class="dek">{e(blk["note"])}</p>' if blk.get("note") else "") + _themes(path, blk))
        tr = [x for x in (fp.get("trend") or []) if x.get("day")]
        if tr:
            rows = ""
            for x in tr:
                try:
                    n, pos, neg = int(x.get("n") or 0), int(x.get("pos") or 0), int(x.get("neg") or 0)
                except (TypeError, ValueError):
                    n, pos, neg = 0, 0, 0
                cnt_txt = f' <span class="src">{pos} of {n} comments read were positive, {neg} negative.</span>' if n > 0 else ""
                bar = f'<div class="mb" title="{pos} of {n} positive"><i style="width:{round(100 * pos / n)}%"></i></div>' if n > 0 else ""
                rows += f'<div class="op">{T("fan_pulse.trend", x, "row")}<b>{e(x["day"])}.</b> {e(x.get("line", ""))}{cnt_txt}{bar}</div>'
            pulse += (f'<h3>{e(fp.get("trend_title", "The week so far"))}</h3>'
                      + (f'<p class="dek">{e(fp["trend_note"])}</p>' if fp.get("trend_note") else "") + f'<div class="card">{rows}</div>')
        wds = [x for x in (fp.get("words") or []) if x.get("w")]
        if wds:
            pulse += (f'<h3>{e(fp.get("words_title", "Words of the week"))}</h3>' + (f'<p class="dek">{e(fp["words_note"])}</p>' if fp.get("words_note") else "")
                      + '<div class="card">' + "".join(f'<span class="wd">{e(x["w"])}' + (f'<i>{e(x["n"])}</i>' if x.get("n") else "") + "</span>" for x in wds) + "</div>")
        if L == "logos/":
            pulse += ('<div class="card spot"><p style="margin-top:0"><b>That is the crowd. What do you say?</b> Agree with it or argue with it. '
                      'Send your take and it goes up in the Huddle with your name on it.</p><p style="margin:0"><a class="btn js-hsend" href="#huddle">Send your take</a></p></div>')
        pulse += h_src(fp.get("sources"))
        lines = "".join(f'<p class="src"><b>{e(lbl)}:</b> {e(fp[key]["mood"])}</p>' for key, lbl in (("bears", "Bears fans"), ("opp", "Bulletin board")) if (fp.get(key) or {}).get("mood"))
        if qcard or lines:
            fanvoice = (qcard or '<div class="card fv"><span class="fvk">Fan voice</span>') + lines + '<p class="src"><a href="#pulse">See the Fan Pulse</a> &middot; Agree or disagree? <a href="#huddle">Send your take</a></p></div>'

    # ---- The Huddle (family and friends): its own tab; Today gets one line pointing to it
    hu = c.get("huddle")
    huddle, huddle_line = "", ""
    if hu:
        items = hu.get("items", [])
        form = str(hu.get("form_url", ""))
        hbtn = f'<a class="btn" href="{e(form)}" target="_blank" rel="noopener">{e(hu.get("button", HUDDLE_BTN))}</a>' if form.startswith("https://") else ""
        groups = ""
        kinds = [k for k, _ in HUDDLE_GROUPS]
        for kind, label in HUDDLE_GROUPS + [("", "More from Bears fans")]:
            rows = [x for x in items if (x.get("kind") == kind) or (kind == "" and x.get("kind") not in kinds)]
            if rows:
                groups += f'<h3>{e(label)}</h3><div class="card">' + "".join(
                    f'<div class="op">{T("huddle.items", x, "row")}<b>{e(x["name"])}:</b> {e(x.get("text", ""))}'
                    + "".join(" " + h_link(k["url"], k["text"], k["text"]) for k in x.get("links", []))
                    + f'{h_media(x, "" if L == "logos/" else "../")}</div>' for x in rows) + "</div>"
        hform = huddle_form(c, hu) if L == "logos/" else ""
        jump = '<p style="margin:0 0 6px"><a class="btn js-hsend" href="#huddle">Send yours</a></p>' if (hform and groups) else ""
        huddle = (f'<h2>{e(hu.get("title", "The Huddle"))}</h2><p class="dek">{e(hu.get("note", HUDDLE_NOTE))}</p>{jump}'
                  + (groups or f'<div class="card"><p class="src" style="margin:0">{e(hu.get("empty", HUDDLE_EMPTY))}</p></div>')
                  + f'<div id="hsend"><h3>Send yours</h3><div class="card spot"><p style="margin-top:0"><b>How to send yours:</b> {e(hu.get("how", HUDDLE_HOW))}</p>{hbtn}</div>{hform}</div>')
        n = len(items)
        huddle_line = (f'<div class="card cons"><b>The Huddle:</b> '
                       + (f'{n} from Bears fans so far: score guesses, props, takes and more. ' if n else "Bears fans: text Chris your final score prediction, player props or parlays, a video, or any take you have, whether it is a comment, video, or voice message. It goes up here with each issue, in the Huddle on the Fans tab. ")
                       + '<a href="#huddle">See the Huddle</a></div>')
    wl = c.get("welcome")
    welcome_card = (f'<details class="card cons note"><summary><b>A note from Chris:</b> {e(wl["title"])}</summary>' + "".join(f"<p>{e(p)}</p>" for p in wl["text"]) + (f'<p>{e(wl["sign"])}</p>' if wl.get("sign") else "") + '</details>') if wl else ""
    dv = c.get("daily_video")
    if c.get("gameday"):
        lead_vid = ""   # game days: the game-day block owns the top of Today
    elif dv and dv.get("url"):
        lead_vid = (f'<h3>Today\'s video{S("daily_video")}</h3>' + h_vids([dv])
                    + (f'<p class="src dvw"><b>Why this one:</b> {e(dv["why"])}</p>' if dv.get("why") else ""))
    else:
        fv = next((v for v in (c.get("trending") or []) if yt_here(v) and "slobby" not in (str(v.get("channel", "")) + str(v.get("title", ""))).lower()), None)
        lead_vid = (f'<h3>{e(c.get("trending_title") or "Top video")}: the top video</h3>' + h_vids([fv])) if fv else ""
    # ---- v11.0: a written piece from Chris over Today's video (content.feature)
    live = (L == "logos/")
    fe = c.get("feature") or {}
    if fe.get("paras") and fe.get("today", True):
        fe_card = (f'<div class="card tk fe"><span class="tkk">{e(fe.get("label", "Chris\'s pick"))}{S("feature")}</span>'
                   f'<h3 style="margin:4px 0 0">{e(fe.get("title", ""))}</h3>'
                   + "".join(f"<p>{e(x)}</p>" for x in fe["paras"])
                   + fe_video(fe, c)
                   + (f'<p class="src">{e(fe["note"])}</p>' if fe.get("note") else "")
                   + ((f'<div class="rate" data-id="{e(fe.get("id", "pick"))}" data-ev="pick_rating"><span><b>More picks like this?</b></span>'
                       '<button type="button" class="js-rate" data-v="up" aria-label="Yes, more picks like this">&#128077; Yes</button>'
                       '<button type="button" class="js-rate" data-v="down" aria-label="No, skip these">&#128078; No</button>'
                       f'<a class="src" href="mailto:{e(HUDDLE_EMAIL)}?subject=Chris%27s%20pick">Tell me why</a></div>') if live else "")
                   + h_src(fe.get("sources")) + "</div>")
        lead_vid = fe_card + lead_vid
    tabnames = dict(TABS)
    # ---- v10.7: Chris's instant take, the fan play-by-play and Gus (The Last Honk)
    live = (L == "logos/")
    tk = c.get("take") or {}
    take_card = ""
    if tk.get("paras") and tk.get("today", True):
        rate = ""
        if live:
            tid = e(tk.get("id", "take"))
            rate = (f'<div class="rate" data-id="{tid}"><span><b>Keep these coming?</b></span>'
                    '<button type="button" class="js-rate" data-v="up" aria-label="Yes, keep them coming">&#128077; Yes</button>'
                    '<button type="button" class="js-rate" data-v="down" aria-label="No, drop them">&#128078; No</button>'
                    f'<a class="src" href="mailto:{e(HUDDLE_EMAIL)}?subject=Take">Tell me why</a></div>')
        take_card = (f'<div class="card tk"><span class="tkk">{e(tk.get("label", "Instant take"))}{S("take")}</span>'
                     f'<h3 style="margin:4px 0 0">{e(tk.get("title", ""))}</h3>' + "".join(f"<p>{e(x)}</p>" for x in tk["paras"])
                     + (f'<p class="src">{e(tk["note"])}</p>' if tk.get("note") else "") + rate + h_src(tk.get("sources")) + "</div>")
    pb = c.get("fan_pbp") or {}
    pbp_full, pbp_card = "", ""
    if pb.get("moments"):
        def _mo(x):
            return (f'<div class="mo">{T("fan_pbp.moments", x, "row")}<span class="clk">{e(x.get("clock", ""))}</span>'
                    + (f'<span class="md">{e(x["mood"])}</span>' if x.get("mood") else "")
                    + f'<div><b>{e(x.get("play", ""))}</b></div><div>{e(x.get("fans", ""))}</div>'
                    + (f'<div class="src"><b>Other side:</b> {e(x["opp"])}</div>' if x.get("opp") else "") + "</div>")
        pbp_full = (f'<h3 id="pbp">{e(pb.get("title", "Fan play-by-play"))}</h3>' + (f'<p class="dek">{e(pb["note"])}</p>' if pb.get("note") else "")
                    + '<div class="card pbp">' + "".join(_mo(x) for x in pb["moments"]) + "</div>" + h_src(pb.get("sources")))
        if pb.get("today"):
            tops = [x for x in pb["moments"] if x.get("top")][:3] or pb["moments"][:3]
            pbp_card = (f'<div class="card pbp"><span class="tkk">{e(pb.get("title", "Fan play-by-play"))}</span>' + "".join(_mo(x) for x in tops)
                        + '<p style="margin:8px 0 0"><a class="btn" href="#pulse">See every moment</a></p></div>')
    gs = c.get("gus") or {}
    gus_card = ""
    if gs.get("media") or gs.get("script"):
        base = "" if live else "../"
        poster = str(gs.get("poster", ""))
        img = f'<img src="{e(base + poster)}" alt="Gus the goose, an AI character">' if poster.startswith("media/") else ""
        gus_card = (f'<div class="card gus"><span class="tkk">{e(gs.get("title", "The Last Honk"))}</span>{img}'
                    + (f'<p style="margin-top:4px">{e(gs["note"])}</p>' if gs.get("note") else "")
                    + h_media(gs, base) + (f'<p class="src" style="clear:both">{e(gs["label"])}</p>' if gs.get("label") else '<div style="clear:both"></div>') + '</div>')
    # ---- v11.3: other character videos (content.clips), same card as Gus
    clips_today, clips_fun = "", ""
    for cl in (c.get("clips") or []):
        if not isinstance(cl, dict) or not cl.get("media"):
            continue
        cbase = "" if live else "../"
        cposter = str(cl.get("poster", ""))
        cimg = f'<img src="{e(cbase + cposter)}" alt="{e(cl.get("alt", "Lakefront Gridiron characters, AI characters"))}">' if cposter.startswith("media/") else ""
        ccard = (f'<div class="card gus"><span class="tkk">{e(cl.get("title", "From the lot"))}</span>{cimg}'
                 + (f'<p style="margin-top:4px">{e(cl["note"])}</p>' if cl.get("note") else "")
                 + h_media(cl, cbase) + '<div style="clear:both"></div></div>')
        if cl.get("today"):
            clips_today += ccard
        else:
            clips_fun += ccard
    rd = "".join(f'<li>{e(t["text"])} <a href="#{e(t["tab"])}">{e(tabnames.get(t["tab"], "See it"))}</a></li>' for t in (c.get("teasers") or [])[:5] if t.get("text") and t.get("tab"))
    rundown = f'<div class="card"><h3 style="margin-top:0">The rundown</h3><ul class="rd">{rd}</ul></div>' if rd else ""
    xt = expert_tally(ng)
    nextcard = (f'<div class="card ngs"><b>Next game:</b> {e(sb["next"]["text"])} <a href="#next-game">Game preview</a> &middot; <a href="#injuries">Injuries</a>'
                + (' &middot; <a href="#huddle">Make your call in the Huddle</a>' if hu else "")
                + (f'<div class="xpl"><b>Expert picks:</b> {e(xt["line"])} {e(xt["avg"])} <a href="#next-game">See every pick</a></div>' if xt else "") + '</div>')
    today = f'''{fanvoice}{gameday}<h2>{e(c["headline"])}</h2><p class="dek">{e(c["dek"])}</p>
{take_card}{gus_card if gs.get("today") else ""}{clips_today}{pbp_card}
{lead_vid}
{rundown}
{nextcard}
{welcome_card}
<h3>Since the last issue</h3><div class="card">{qh}</div>
{huddle_line}
<div class="card cons"><h3 style="margin-top:0">The consensus</h3>{h_ul([T("overview.consensus", x, "text") + e(x) for x in ov["consensus"]])}</div>
<div class="grid"><div class="card"><h3 style="margin-top:0">The week in review{S("overview.week")}</h3>{"".join(f"<p>{e(p)}</p>" for p in ov["week"])}</div>
<div class="card"><h3 style="margin-top:0">What the Bears need to do</h3>{h_ul([f"{T('overview.needs', x, 'row')}<b>{e(x['title'])}</b> {e(x['text'])}" for x in ov["needs"]])}</div></div>{h_src(ov.get("sources"))}
{rooting}'''
    stats_extra = f'''<h3>By the numbers</h3><div class="tiles">{tiles}</div><div class="src">Navy is good news, orange is a worry. {e(c.get("numbers_note", ""))}</div>
<h3>Key player highlights</h3><div class="card">{h_ul([f"{T('players', p)}<b>{e(p['name'])}:</b> {e(p['text'])} {h_link(p.get('url'), p.get('link_text', 'Watch'), p['name'])}" for p in c["players"]])}</div>'''
    news_extra = f'''<h3>Coach's corner</h3><div class="card">{"".join(f"<p>{T('coach', x)}{e(x['text'])} {h_link(x.get('url'), x.get('link_text', 'Watch'))}</p>" for x in c["coach"])}</div>'''

    # ---- Opinions: summary, then the take worth your time, then National, Chicago, shows
    ops = ""
    for grp, key in (("National", "national"), ("Chicago", "chicago"), ("Podcasts and YouTube shows", "shows")):
        if op.get(key):
            ops += f'<h3>{grp}</h3><div class="card">' + "".join(f'<div class="op">{T("opinions." + key, o)}<b>{e(o["who"])}.</b> {e(o["text"])} {h_link(o.get("url"), o.get("link_text", "Read"), o["who"])}</div>' for o in op[key]) + "</div>"
    sp = op.get("spotlight")
    spot = ""
    if sp:
        more = ""
        if op.get("interesting"):
            more = "<h3>Other points worth knowing</h3>" + h_ul([f"{T('opinions.interesting', x)}{e(x['text'])} {h_link(x.get('url'), 'Source')}" for x in op["interesting"]])
        spot = (f'<div class="card spot"><h3 style="margin-top:0">The take worth your time{S("opinions.spotlight")}</h3><p style="font-size:19px"><b>{e(sp["who"])}.</b> {e(sp["text"])} {h_link(sp.get("url"), "Read", sp["who"])}</p>'
                f'<p class="src" style="font-size:15px"><i>Why it stands out:</i> {e(sp["why"])}</p>{more}</div>')
    opinions = f'''<h2>Summary of opinions</h2><p class="dek">What the people paid to talk about the Bears are saying.</p>
<div class="card cons"><h3 style="margin-top:0">The summary{S("opinions.summary")}</h3><p><b>Agree:</b> {e(op["summary"]["agree"])}</p><p><b>Worry:</b> {e(op["summary"]["worry"])}</p><p style="margin-bottom:0"><b>The argument:</b> {e(op["summary"]["argument"])}</p></div>
{spot}{ops}'''

    # ---- Injuries
    inj, ir = c["injuries"], c["ir"]
    opp = ng.get("opponent", "opponent")
    oi, oir = ng.get("opp_injuries"), ng.get("opp_ir")
    opp_rep = opp_irb = ""
    if oi and (oi.get("rows") or oi.get("note")):
        oirows = [inj_row(r, T('next_game.opp_injuries.rows', r, 'row')) for r in oi.get("rows", [])]
        opp_rep = (f'<h3>{e(opp)} injury report</h3><p class="dek">{e(oi.get("note", ""))}</p>'
                   + (f'<div class="card">{h_table(INJ_HEAD, oirows, 2, "stack")}{h_src(oi.get("sources"))}</div>' if oirows else h_src(oi.get("sources"))))
    if oir and oir.get("rows"):
        oirr = [[f"{T('next_game.opp_ir.rows', r, 'row')}<b>{e(r['player'])}</b> <span class=src>{e(r['pos'])}</span>", e(r["injury"]), e(r["back"])] for r in oir["rows"]]
        opp_irb = (f'<h3>{e(opp)} injured reserve</h3><p class="dek">{e(oir.get("note", ""))}</p>'
                   f'<div class="card">{h_table(["Player", "Injury", "Expected back"], oirr, 9, "stack")}{h_src(oir.get("sources"))}</div>')
    both = bool(opp_rep or opp_irb)
    h_rep = "Bears injury report" if both else "This week's report"
    h_ir = "Bears injured reserve" if both else "Injured reserve"
    injuries = f'''<h2>Injuries</h2><p class="dek">{e(inj["note"])}</p>
<h3>{h_rep}</h3><div class="card">{h_table(INJ_HEAD, [inj_row(r, T('injuries.rows', r, 'row')) for r in inj["rows"]], 2, "stack")}{h_src(inj.get("sources"))}</div>
{opp_rep}
<h3>{h_ir}</h3><p class="dek">{e(ir["note"])}</p><div class="card">{h_table(["Player", "Injury", "Expected back"], [[f"{T('ir.rows', r, 'row')}<b>{e(r['player'])}</b> <span class=src>{e(r['pos'])}</span>", e(r["injury"]), e(r["back"])] for r in ir["rows"]], 9, "stack")}{h_src(ir.get("sources"))}</div>
{opp_irb}
<h3>{e(c["roster"].get("title", "Roster moves and team news"))}</h3><div class="card">{h_ul([f"{T('roster.items', x)}{e(x['text'])} {h_link(x.get('url'), 'Read')}" for x in c["roster"]["items"]])}{h_src(c["roster"].get("sources"))}</div>'''

    # ---- Next game
    snap = "".join(f'<tr><td>{T("next_game.snapshot", x, "row")}{e(x["label"])}</td><td>{e(x["value"])}</td></tr>' for x in ng["snapshot"])
    bold = ""
    if ng.get("bold"):
        bold = '<h3>Bold predictions</h3><div class="card">' + h_ul([T("next_game.bold", x, "text") + e(x) for x in ng["bold"]]) + "</div>"
    pk = c.get("pickem")
    pickem = ""
    if pk:
        board = ""
        if pk.get("standings"):
            board = h_table(["Player", "Points", "Last pick"], [[f"<b>{e(r['name'])}</b>", e(r["points"]), e(r.get("last", "-"))] for r in pk["standings"]], 1)
        pickem = f'<h3>{e(pk["title"])}{S("pickem")}</h3><div class="card spot"><p style="margin-top:0">{e(pk["how"])}</p>{h_ul([e(x) for x in pk.get("rules", [])])}{board}</div>'
    opp = ng.get("opponent", "opponent")

    def sw(lst, path):
        return h_ul([f"{T(path, x, 'row')}<b>{e(x['title'])}</b> {e(x['text'])}" for x in lst])

    opp_sw = ""
    if ng.get("strengths") or ng.get("weaknesses"):
        opp_sw = (f'<h3>{e(opp)}: strengths and weaknesses</h3><div class="grid">'
                  f'<div class="card"><h3 style="margin-top:0">Strengths</h3>{sw(ng.get("strengths", []), "next_game.strengths")}</div>'
                  f'<div class="card"><h3 style="margin-top:0">Weaknesses</h3>{sw(ng.get("weaknesses", []), "next_game.weaknesses")}</div></div>'
                  + h_src(ng.get("sw_sources")))
    ost = ng.get("opp_stats")
    opp_stats = ""
    if ost and ost.get("ranks"):
        orank = ost["ranks"]

        def cell(r):
            return f"{e(r['pg'])} <span class=src>({rank_text(r)})</span>" if r else "-"

        trows = []
        for side, keys in (("off", OFF), ("def", DEF)):
            for k, lab in keys:
                b, o = ranks.get(side, {}).get(k), orank.get(side, {}).get(k)
                if b or o:
                    trows.append([e(lab), cell(b), cell(o)])
        opp_stats = (f'<h3>Tale of the tape{S("next_game.opp_stats")}</h3><p class="dek">{e(ost.get("note", ""))}</p>'
                     f'<div class="card scroll">{h_table(["Per game (NFL rank)", "Bears", opp], trows, 1)}</div>'
                     f'<h3>Where the {e(opp)} rank in the NFL</h3><div class="card">{h_rankstrip({"ranks": orank})}'
                     f'<div class="src">Blue dot: top 10. Gray: middle of the league. Orange: bottom 10. Rank 1 is best in every row.</div>{h_src(ost.get("sources"))}</div>')
    ol = ng.get("opp_leaders")
    opp_leaders = ""
    if ol and ol.get("rows"):
        olrows = [[f"{T('next_game.opp_leaders.rows', r, 'row')}<b>{e(r['name'])}</b> <span class=src>{e(r['pos'])}</span>", e(r["line"])] for r in ol["rows"]]
        opp_leaders = (f'<h3>{e(opp)} leaders</h3><div class="card">{h_table(["Player", "Season so far"], olrows, 9, "stack")}'
                       f'<div class="src">{e(ol.get("note", ""))}</div>{h_src(ol.get("sources"))}</div>')
    opp_inj = (f'<p class="src">Injuries: the Bears and {e(opp)} injury reports and injured reserve lists are together on <a href="#injuries">the Injuries tab</a>.</p>'
               if both else "")
    experts = ""
    if xt:
        def xscore(r):
            if not (isinstance(r.get("bears"), (int, float)) and isinstance(r.get("opp"), (int, float))):
                return "No score given"
            hi, lo = max(r["bears"], r["opp"]), min(r["bears"], r["opp"])
            return f"{hi}-{lo}"
        xrows = [[f"{T('next_game.experts.rows', r, 'row')}<b>{e(r['who'])}</b> <span class=src>{e(r.get('outlet', '')) if (r.get('via') or not r.get('url')) else ''}{(', ' + e(r['via'])) if r.get('via') else ''}</span> "
                  f"{h_pill(r['url'], (outlet(r['url']) if r.get('via') else r.get('outlet')) or 'Source') if r.get('url') else ''}",
                  ("<b>" + e(r["winner"]) + "</b>") if str(r["winner"]).strip().lower() == "bears" else e(r["winner"]), xscore(r)] for r in xt["rows"]]
        xp = ng.get("experts") or {}
        xbar = f'<div class="mb" title="{xt["us"]} of {xt["n"]} pick the Bears"><i style="width:{round(100 * xt["us"] / xt["n"])}%"></i></div>'
        xcall = ' Think they have it wrong? <a href="#huddle">Make your call in the Huddle.</a>' if hu else ""
        experts = (f'<h3>Expert picks</h3><div class="card"><p style="margin:0"><b>{e(xt["line"])}</b> {e(xt["avg"])}</p>{xbar}'
                   f'{h_table(["Expert", "Pick", "Score"], xrows, 9, "xpt")}'
                   f'<div class="src">{e(xp.get("note", ""))} The count and the average are added up from the picks in this table.{xcall}</div>{h_src(xp.get("sources"))}</div>')
    pk = ng.get("picks") or []
    picks_block = (f'<h3>{"Models and betting leans" if experts else "Predictions and picks"}</h3><div class="card">'
                   + h_ul([f"{T('next_game.picks', p)}<b>{e(p['who'])}:</b> {e(p['text'])} {h_link(p.get('url'), 'Source')}" for p in pk]) + "</div>") if pk else ""
    nextg = f'''<h2>Next game: {e(ng["title"])}</h2><p class="dek">{e(sb["next"]["text"])}</p>
<div class="card ng"><img src="{L}helmet.png" alt="Lakefront Gridiron logo"><table style="flex:1;min-width:240px">{snap}</table></div>
<div class="grid"><div class="card"><h3 style="margin-top:0">How to watch</h3><table>{"".join(f"<tr><td>{T('next_game.watch', w, 'row')}<b>{e(w['label'])}</b></td><td>{e(w['value'])}</td></tr>" for w in ng["watch"])}</table></div>
<div class="card"><h3 style="margin-top:0">Line and odds</h3><table>{"".join(f"<tr><td>{T('next_game.line', w, 'row')}<b>{e(w['label'])}</b></td><td>{e(w['value'])}</td></tr>" for w in ng["line"])}</table></div></div>
{experts}
{picks_block}
{pickem}
{bold}
<h3>Scouting the {e(ng.get("opponent", "opponent"))}</h3><div class="card">{h_ul([T("next_game.scouting", x, "text") + e(x) for x in ng["scouting"]])}</div>
{opp_sw}{opp_stats}{opp_leaders}{opp_inj}
<h3>Key analysis{S("next_game.analysis")}</h3><div class="card">{"".join(f"<p>{e(p)}</p>" for p in ng["analysis"])}</div>
<h3>Keys to a win</h3><div class="card">{h_ul([f"{T('next_game.keys', k, 'row')}<b>{e(k['title'])}</b> {e(k['text'])}" for k in ng["keys"]])}</div>{h_src(ng.get("sources"))}'''

    # ---- Rankings and stats
    legend = "".join(f'<span><i style="background:{LEG[i % len(LEG)]}"></i>{e(n)}</span>' for i, n in enumerate(c["power_history"]["series"]))

    def togs(side, keys):
        out = ""
        for i, (k, lab) in enumerate(keys):
            r = ranks.get(side, {}).get(k)
            chip = f"<small>{ordinal(r['rank'])}</small>" if r else ""
            out += f'<button type="button" data-k="{k}" aria-pressed="{str(i == 0).lower()}">{e(lab)}{chip}</button>'
        return out

    strip = ""
    if ranks:
        strip = (f'<h3>Where the Bears rank in the NFL{S("stats.ranks")}</h3><p class="dek">{e(ranks.get("note", ""))}</p><div class="card">{h_rankstrip(st)}'
                 f'<div class="src">Blue dot: top 10. Gray: middle of the league. Orange: bottom 10. Rank 1 is best in every row.</div>{h_src(ranks.get("sources"))}</div>')
    xs = st.get("extras")
    extras = ""
    if xs:
        def xl(lst):
            return h_ul([f"<b>{ordinal(x['rank'])}</b> in {e(x['label'])}: {e(x['value'])}" for x in lst])
        extras = (f'<h3>Strengths and soft spots{S("stats.extras")}</h3><p class="dek">{e(xs.get("note", ""))}</p><div class="grid"><div class="card"><h3 style="margin-top:0">Best ranks</h3>{xl(xs["best"])}</div>'
                  f'<div class="card"><h3 style="margin-top:0">Worst ranks</h3>{xl(xs["worst"])}</div></div>{h_src(xs.get("sources"))}')
    ld = c.get("leaders")
    leaders = ""
    if ld:
        lrows = [[f"{T('leaders.rows', r, 'row')}<b>{e(r['name'])}</b> <span class=src>{e(r['pos'])}</span>", e(r["line"])] for r in ld["rows"]]
        leaders = f'<h3>Season leaders</h3><div class="card">{h_table(["Player", "Season so far"], lrows, 9, "stack")}<div class="src">{e(ld.get("note", ""))}</div>{h_src(ld.get("sources"))}</div>'
    gl = c.get("glossary")
    glossary = ""
    if gl:
        glossary = '<h3>Football words in plain English</h3><div class="card">' + h_ul([f"<b>{e(g['term'])}:</b> {e(g['text'])}" for g in gl]) + "</div>"
    rv = rk.get("video")
    rkvid = (f'<h3>{e(rv.get("heading", "Watch: the power rankings"))}</h3>' + h_vids([rv])) if rv and rv.get("url") else ""
    stats = f'''<h2>Rankings and stats</h2><p class="dek">{e(rk["note"])}</p>
<h3>Power rankings, week to week</h3><div class="card"><div class="legend">{legend}</div><div class="fig" id="f-power"><svg role="img" aria-label="Bears power rankings by week"></svg></div>
<div class="src">Rank 1 is best. Each point is the ranking published entering that week.</div></div>
<div class="card scroll">{h_table(rk["headers"], [[T("rankings.rows", r, "row") + e(r[0])] + [e(x) for x in r[1:]] for r in rk["rows"]], 1, "stack")}<p>{e(rk.get("after", ""))}</p>{h_src(rk.get("sources"))}</div>{rkvid}
{strip}
<h3>Offense by game</h3><div class="card"><div class="tog" id="f-off-t">{togs("off", OFF)}</div><div class="rkline" id="f-off-r"></div><div class="fig" id="f-off"><svg role="img" aria-label="Bears offense by game"></svg></div><div class="src">Orange bars are losses. The rest are wins. The dashed line is the season average.</div></div>
<h3>Defense by game</h3><div class="card"><div class="tog" id="f-def-t">{togs("def", DEF)}</div><div class="rkline" id="f-def-r"></div><div class="fig" id="f-def"><svg role="img" aria-label="Bears defense by game"></svg></div><div class="src">{e(st["note"])}</div></div>
{extras}{leaders}
<div class="grid"><div class="card scroll"><h3 style="margin-top:0">Season totals</h3>{h_table(["", "Total", "Per game", "NFL rank"], [[e(x) for x in r] for r in season_rows(st)])}</div>
<div class="card"><h3 style="margin-top:0">Advanced ranks{S("rank_snapshots.rows")}</h3>{h_table(["Date", "Measure", "Offense", "Defense"], [[e(r["date"]), e(r["measure"]), e(r["off"]), e(r["def"])] for r in c["rank_snapshots"]["rows"]], 2)}{h_src(c["rank_snapshots"].get("sources"))}</div></div>
{glossary}'''

    # ---- Standings and odds
    big = ""
    for b in od["bears"]:
        odds = b.get("odds") or fair_odds(b["pct"])
        big += f'<div><b>{pct(b["pct"])}</b><em>{e(odds)}</em><span>{e(b["label"])}<br>{e(b["src"])}</span></div>'
    divs = ""
    for d in od["divisions"]:
        drows = [[("<b>" + e(tm) + "</b>") if tm == "Bears" else e(tm), pct(p), fair_odds(p)] for tm, p in d["teams"]]
        divs += f'<div class="card"><h3 style="margin-top:0">{e(d["name"])}</h3>{h_table(["Team", "Chance", "Odds"], drows)}</div>'
    sofar = h_table(["Week", "Opponent", "Result"], [[e(g["wk"]), e(("at " + g["opp"][1:]) if g["opp"].startswith("@") else ("vs. " + g["opp"])), f"<b>{e(g['res'])}</b>"] for g in st["games"]], 2)
    if_today = f'<p class="dek">{S("standings.if_today")}{e(s["if_today"])}</p>' if s.get("if_today") else ""
    howto = f'<div class="card cons"><b>How to read the odds.</b> {e(od["how_to"])}</div>' if od.get("how_to") else ""
    standings = f'''<h2>Standings and odds</h2><p class="dek">{e(s["note"])}</p>
<div class="grid"><div class="card">{S("standings.division")}{h_table(["NFC North", "W-L"], [[e(r["team"]), e(r["rec"])] for r in s["division"]])}</div><div class="card">{S("standings.nfc")}{h_table(["NFC playoff seeds", "W-L"], [[f'{e(r["seed"])}. {e(r["team"])}', e(r["rec"])] for r in s["nfc"]])}</div></div>{if_today}
<h3>Bears chances{S("odds.bears")}</h3><div class="big3">{big}</div>
<div class="card"><div class="legend"><span><i style="background:var(--win)"></i>Make playoffs</span><span><i style="background:#BE4C0C"></i>Win NFC North</span></div><div class="fig" id="f-chance"><svg role="img" aria-label="Bears playoff and division chances over time"></svg></div><div class="src">{e(od["trend_note"])}</div></div>
{howto}
<h3>Division chances, all 8 divisions{S("odds.divisions")}</h3><div class="grid3">{divs}</div><div class="src">{e(od["div_note"])}</div>
<h3>Odds to win it all</h3><div class="grid"><div class="card"><h3 style="margin-top:0">Win the NFC{S("odds.nfc")}</h3>{h_bars(od["nfc"])}</div><div class="card"><h3 style="margin-top:0">Win the AFC{S("odds.afc")}</h3>{h_bars(od["afc"])}</div></div>
<div class="card"><h3 style="margin-top:0">Win the Super Bowl{S("odds.sb")}</h3>{h_bars(od["sb"])}<div class="src">{e(od["note"])}</div>{h_src(od.get("sources"))}</div>
<div class="grid"><div><h3>Season so far</h3><div class="card">{sofar}</div></div>
<div><h3>Remaining schedule</h3><div class="card scroll">{h_table(["Date", "Game", "Time (ET)"], [[f"<b>{e(g['date'])}</b>", e(g["game"]), e(g["time"])] for g in c["schedule"]["games"]], 2)}<p>{e(c["schedule"]["note"])}</p></div></div></div>'''

    # ---- Videos
    # Slobby the Bear lives in the Fun tab (Chris, Nov 30): his videos are left out of the Videos lists, with one pointer instead
    def noslob(lst):
        return [v for v in (lst or []) if "slobby" not in (str(v.get("channel", "")) + " " + str(v.get("title", ""))).lower()]
    fr = c.get("fresh")
    fresh = f'<h3>{e(fr["title"])}</h3><p class="dek">{e(fr["note"])}</p>{h_vids(noslob(fr["items"]), tag=vt("fresh.items"))}' if fr else ""
    slob_ptr = (f'<div class="card cons"><b>Slobby the Bear:</b> his newest video is in <a href="#fun">the Fun tab</a>.</div>' if c.get("slobby") else "")
    # ---- Press conferences: their own tab (Chris, Nov 30), grouped by the day posted, newest first
    pr = c.get("pressers")
    pressers = ""
    if pr and pr.get("items"):
        days, groups = [], {}
        for x in pr["items"]:
            d = x.get("day") or ""
            if d not in groups:
                days.append(d)
                groups[d] = []
            groups[d].append(x)
        body = "".join((f"<h3>{e(d)}</h3>" if d else "") + h_vids(groups[d], tag=vt("pressers.items")) for d in days)
        pressers = (f'<h2>{e(pr.get("title", PR_TITLE))}</h2><p class="dek">{e(pr.get("note", PR_NOTE))}</p>'
                    + body + h_src(pr.get("sources")))
    ph = c.get("photos")
    photos = ""
    if ph:
        cards = "".join(f'<a class="vid" href="{e(x["url"])}" target="_blank" rel="noopener"><strong>{T("photos.items", x)}&#9635; {e(x["title"])}</strong><span>{e(x["source"])}. {e(x.get("note", ""))}</span></a>' for x in ph["items"])
        photos = f'<h3>{e(ph["title"])}</h3><p class="dek">{e(ph["note"])}</p><div class="vids">{cards}</div>'
    jk = c.get("joniak")
    joniak = ""
    if jk:
        joniak = (f'<div class="card spot"><h3 style="margin-top:0">{e(jk.get("title", JK_TITLE))}{S("joniak")}</h3>'
                  f'<p style="margin:0 0 6px">{e(jk.get("text", ""))}</p>'
                  + (f'<div class="vid yt jk">{h_thumb(jk["url"], jk.get("title", JK_TITLE), yt_here(jk))}<span class="vact"><a href="{e(jk["url"])}" target="_blank" rel="noopener">Watch on YouTube</a></span></div>' if yt_id(jk["url"]) else
                     f'<a class="btn" href="{e(jk["url"])}" target="_blank" rel="noopener">&#9654; {e(jk.get("link_text", JK_LINK))}</a>') +
                  f'{h_src(jk.get("sources"))}</div>')
    qb = c.get("qb")
    qbblock = (f'<h3>{e(qb.get("title", "Caleb Williams on film"))}</h3><p class="dek">{e(qb.get("note", ""))}</p>'
               + h_vids(qb["items"], tag=vt("qb.items")) + h_src(qb.get("sources"))) if qb and qb.get("items") else ""
    wp = [v for v in (c.get("week_picks") or []) if v.get("url")]
    picks = (f'<h3>This week\'s picks</h3><p class="dek">Each day\'s video from the Today page, newest first.</p>' + h_vids(wp, tag=vt("week_picks"))) if wp else ""
    rp = c.get("replay")
    replay = (f'<h3>{e(rp.get("title", "Rewatch the game"))}</h3><p class="dek">{e(rp.get("note", ""))}</p>'
              + h_vids(rp["items"], tag=vt("replay.items")) + h_src(rp.get("sources"))) if rp and rp.get("items") else ""
    videos = f'''<h2>Watch</h2><p class="dek">Every link is free. No cable login or subscription.</p>
{joniak}
{picks}
{qbblock}
{replay}
<h3>{e(c.get("trending_title", "Most talked about"))}</h3><p class="dek">{e(c.get("trending_note", ""))}</p>{h_vids(noslob(c["trending"]), True, vt("trending"))}
{fresh}
<h3>Short clips</h3>{h_vids(noslob(c["shorts"]), tag=vt("shorts"))}
{slob_ptr}
{photos}
<h3>More to watch</h3>{h_vids(noslob(c["videos"]), tag=vt("videos"))}
<h3>Your channels</h3><div class="chips">{"".join(f'<a href="{e(ch["url"])}" target="_blank" rel="noopener">{e(ch["name"])}</a>' for ch in c["channels"])}</div>
<div class="card">{h_ul([f"<b>{e(ch['name'])}:</b> {e(ch.get('blurb', ''))}" for ch in c["channels"]])}</div>
<h3>More channels you may like</h3><div class="card">{h_ul([f"{h_link(ch['url'], ch['name'])}: {e(ch.get('blurb', ''))}" for ch in c.get("more_channels", [])])}</div>'''

    # ---- Fan reactions: Bears fans after every win; rival fans only after a win over an NFC North team
    fa = c.get("fans")
    fans = ""
    if fa:
        fans = f'<h2>{e(fa.get("title", "Fan reactions"))}</h2><p class="dek">{e(fa.get("note", ""))}</p>'
        for key in ("celebrate", "rivals"):
            blk = fa.get(key)
            if blk and blk.get("items"):
                fans += (f'<h3>{e(blk["title"])}</h3>' + (f'<p class="dek">{e(blk["note"])}</p>' if blk.get("note") else "")
                         + h_vids(blk["items"], True, vt(f"fans.{key}.items")))
        po = fa.get("posts")
        if po and po.get("items"):
            fans += (f'<h3>{e(po.get("title", "What fans are saying"))}</h3>' + (f'<p class="dek">{e(po["note"])}</p>' if po.get("note") else "")
                     + '<div class="card">' + "".join(f'<div class="op">{T("fans.posts.items", x)}<b>{e(x["who"])}.</b> {e(x["text"])} {h_link(x.get("url"), x.get("link_text", "See it"), x["who"])}</div>' for x in po["items"]) + "</div>")
        fans += h_src(fa.get("sources"))

    # ---- Fun
    sl, hi = c.get("slobby"), c.get("history")
    slobby = ""
    if sl:
        sv = [b for b in sl.get("buttons", []) if yt_id(b.get("url", ""))]
        btns = "".join(f'<a class="btn" href="{e(b["url"])}" target="_blank" rel="noopener">{e(b["text"])}</a>' for b in sl.get("buttons", []) if not yt_id(b.get("url", "")))
        svids = h_vids([{"title": b["text"], "channel": "Slobby The Bear", "url": b["url"], "note": b.get("note", "")} for b in sv]) if sv else ""
        slobby = (f'<div class="ng card spot"><img src="{L}bear-badge.png" alt="Lakefront Gridiron logo" style="width:96px;border-radius:20%"><div style="flex:1;min-width:240px"><h3 style="margin-top:0">{e(sl["title"])}{S("slobby")}</h3>'
                  f'<p>{e(sl["text"])}</p>{btns}{h_src(sl.get("sources"))}</div></div>{svids}')
    history = ""
    if hi:
        history = (f'<h3>{e(hi["title"])}{S("history")}</h3><div class="card"><p style="margin-top:0"><b>{e(hi["date"])}.</b> {e(hi["text"])}</p>{h_src(hi.get("sources"))}</div>')
    nuggets = "".join(f"<p>{T('fun', f)}<b>{e(f['title'])}</b> {e(f['text'])} {h_link(f.get('url'), f.get('link_text', 'More'), f['title'])}</p>" for f in c["fun"])
    facts = ""
    if c.get("facts"):
        fx = c["facts"]
        facts = ('<h3>Did you know?</h3><div class="facts">' + "".join(f'<div class="fact">{T("facts.items", f, "row")}<b>{e(f["head"])}</b><span>{e(f["text"])}</span></div>' for f in fx["items"])
                 + "</div>" + h_src(fx.get("sources")))
    trivia = ""
    if c.get("trivia"):
        trivia = ('<h3>Trivia: tap for the answer</h3>' + "".join(f'<details class="tr"><summary>{T("trivia", t, "row")}{e(t["q"])}</summary><p>{e(t["a"])}</p></details>' for t in c["trivia"]))
    fun = f'''<h2>Fun corner</h2>{"" if gs.get("today") else gus_card}{clips_fun}{slobby}{history}
<h3>Today's nuggets</h3><div class="card">{nuggets}</div>
{facts}{trivia}
<div class="q" style="margin-top:22px"><b>Bears fans question of the day:</b> {e(c["question"])}</div>'''

    pre = "" if L == "logos/" else "../"
    arch_rows, last_wk = [], None
    for a in c.get("archive", []):
        d, lbl = a[0], a[1]
        wk = a[2] if len(a) > 2 and a[2] else ""
        if wk != last_wk and (wk or last_wk):
            arch_rows.append(f'<h3 class="archwk">{e(wk or "Earlier issues")}</h3>')
        last_wk = wk
        arch_rows.append(f'<a href="{pre}archive/{e(d)}.html">{e(lbl)}</a>')
    arch = "".join(arch_rows)
    archive = f'<h2>Archive</h2><p class="dek">Every past issue, newest first, grouped by game week.</p><div class="card arch">{arch or "This is the first issue."}</div>'
    creds = CREDITS + [(x.get("name", ""), x.get("what", "")) for x in (c.get("credits") or []) if x.get("name") and x.get("what")]
    about = (f'<h2>About Lakefront Gridiron</h2><p class="dek">{e(TAGLINE)} One stop for everything Bears.</p>'
             f'<div class="card"><p style="margin-top:0">{e(ORIGIN)}</p><p>It puts the Bears news, injuries, odds, rankings, videos and fan takes in one place, with a link to every source. '
             f'The email goes out Monday, Wednesday and Friday, plus before and after every game. The site is updated on the other days too. It is free.</p>'
             + ('<p><a href="#join" class="btn js-join">Get the email</a></p>' if L == "logos/" else "")
             + f'<p>Have a score guess or a take? Send it in the <a href="#huddle">Huddle</a>. Have an idea for the site or the email? Write to {e(HUDDLE_EMAIL)}. The good ones get built, with credit.</p><p style="margin-bottom:0">Follow Lakefront Gridiron: ' + h_social() + '</p></div>'
             f'<h3>Thanks</h3><div class="card">' + h_ul([f'<b>{e(n)}</b> for {e(w)}.' for n, w in creds]) + '</div>'
             f'<p class="src">{e(HOW_MADE)}</p>'
             f'<p class="src">Lakefront Gridiron is unofficial. It is not affiliated with the Chicago Bears or the NFL. Summaries are our own words, and every item links to where it came from.</p>'
             + (f'<p class="src">{e(PRIVACY_LINE)}</p>' if GA_TAG else ''))
    sx = sources_index(c)
    if sx:
        about += (f'<h3 id="sources">Sources for this issue</h3><div class="card"><p class="src" style="margin-top:0">Every fact on the site has a source. '
                  f'Each section keeps its own list under a "Sources" tap, and all {sum(len(v) for _, v in sx)} are here, by section. Tap a section to open it.</p>'
                  + "".join(f'<details class="src srcs"><summary>{e(name)} ({len(v)})</summary><div>{src_links(v)}</div></details>' for name, v in sx) + '</div>')
    stats += stats_extra
    opinions += news_extra
    pulse = (pulse or '<h2>Fan Pulse</h2>') + pbp_full if pbp_full else pulse
    secs = {"about": about, "today": today, "pulse": pulse, "huddle": huddle, "opinions": opinions, "pressers": pressers, "injuries": injuries, "next-game": nextg, "stats": stats, "standings": standings, "videos": videos, "fans": fans, "fun": fun, "archive": archive}
    # NEW tags: count them per tab, badge the tabs, and list the counts at the top of Today
    tabs = [(k, v) for k, v in TABS if secs.get(k)]
    cnt = {k: v.count('<mark class="nw">') for k, v in secs.items()}
    N.counts = {k: cnt[k] for k, _ in tabs if cnt.get(k)}
    if N.counts:
        names = dict(TABS)
        links = " &middot; ".join(f'<a href="#{k}">{e(names[k])} {n}</a>' for k, n in N.counts.items())
        secs["today"] = (f'<p class="newbar">{PILL}<b>{sum(N.counts.values())} new since {e(N.since)}.</b> Orange NEW tags mark them. The bubble on each tab counts them.</p>' + secs["today"])
    present, names9 = {k for k, _ in tabs}, dict(TABS)
    nav, main = "", ""
    for g, glabel, members in GROUPS:
        ms = [k for k in members if k in present]
        if not ms:
            continue
        n = sum(cnt.get(k, 0) for k in ms)
        nav += f'<a href="#{ms[0]}" data-g="{g}">{e(glabel)}' + (f'<span class="nd" title="{n} new">{n}</span>' if n else "") + "</a>"
        if len(ms) > 1:
            main += f'<div class="sub" data-g="{g}">' + "".join(f'<a href="#{k}">{e(names9[k])}' + (f'<span class="nd">{cnt[k]}</span>' if cnt.get(k) else "") + "</a>" for k in ms) + "</div>"
        main += "".join(f'<section id="{k}" data-g="{g}"' + (' class="nx"' if j else "") + f'>{secs[k]}</section>' for j, k in enumerate(ms))
    hq9 = str(c.get("hq_url") or "").rstrip("/")
    og = (f'<meta property="og:type" content="website"><meta property="og:site_name" content="Lakefront Gridiron"><meta property="og:title" content="{e(c["headline"])}">'
          f'<meta property="og:description" content="{e(c["dek"])}"><meta property="og:url" content="{e(hq9)}/"><meta property="og:image" content="{e(hq9)}/logos/share.png">'
          f'<meta name="twitter:card" content="summary_large_image">') if hq9 else ""
    live = L == "logos/"
    acts = (f'<button type="button" class="btn" id="b-join">Get the email</button><button type="button" class="btn ghost" id="b-share" data-url="{e(hq9)}/" '
            f'data-text="By Bears fans, for Bears fans. One stop for Chicago Bears news, injuries, odds and what fans are saying.">Share</button>'
            '<button type="button" class="btn ghost ahs" id="b-home" aria-expanded="false" aria-controls="homep" hidden>Add to home screen</button>') if live else '<a class="btn" href="../">Go to today\'s page</a>'
    joinp = f'<div id="joinp" class="joinp" hidden><b>Get the email.</b> {e(JOIN_LINE)}{join_form()}</div>{HOME_PANEL}' if live else ""
    ga = (f'<script async src="https://www.googletagmanager.com/gtm.js?id={e(GA_TAG)}"></script>'
          f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());'
          '</script>') if GA_TAG and live else ""
    counter = f'<script data-goatcounter="https://{e(GOATCOUNTER)}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if GOATCOUNTER and live else ""
    home_head = ('<link rel="apple-touch-icon" href="icons/icon-180.png"><link rel="manifest" href="manifest.webmanifest">'
                 '<meta name="theme-color" content="#0F2740"><meta name="apple-mobile-web-app-title" content="Lakefront">')
    data = json.dumps({"power_history": c["power_history"], "stats": {"games": st["games"], "ranks": ranks}, "odds": {"trend": od["trend"]},
                       "kickoff": c.get("kickoff_iso")}).replace("</", "<\\/")
    upd = f' &middot; Updated {e(c["updated_label"])}' if c.get("updated_label") else ""
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{ga}<title>Lakefront Gridiron</title>
<meta name="description" content="Lakefront Gridiron: by Bears fans, for Bears fans. One stop for Chicago Bears news, injuries, odds, rankings, video and what fans are saying. Unofficial.">
{og}<link rel="icon" href="{L}c-bears.png">{home_head if live else f'<link rel="apple-touch-icon" href="{L}c-bears.png">'}
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Inter:wght@400;600;700&family=Source+Serif+4:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="top"><div class="brand">{WORDMARK}<div><p class="tagl">{e(TAGLINE)}</p>
<p style="margin:0">Chicago Bears &middot; Issue #{e(c["issue"])} &middot; {e(c["date_label"])}{upd}</p></div><div class="acts">{acts}</div></div>{joinp}
<div class="strip"><span class="cd"><b>{e(c["countdown_days"])}</b> {e(c["countdown_label"])}</span><span>{e(sb["label"])}: {e(sb["us"])}, {e(sb["them"])}</span>
<span>{e(sb["record"])} &middot; {e(sb["division"])} &middot; NFC seed {e(sb["seed"])}</span></div></header><div class="stripes"></div>
<nav>{nav}</nav><main>{main}</main>
<footer><img src="{L}c-bears.png" alt="Lakefront Gridiron logo"><br>An unofficial Bears fan page built each day from public reporting. Summaries are our own words.<br>
Not affiliated with the Chicago Bears or the NFL.<br><span class="soc">Follow Lakefront Gridiron: {h_social()}</span><br><a href="#about">About</a></footer>
<script type="application/json" id="d">{data}</script>
<script>{JS}</script><script>{JS9}</script>{counter}</body></html>'''


def main():
    content, logos, out = sys.argv[1], sys.argv[2], sys.argv[3]
    c = json.load(open(content))
    prev = json.load(open(sys.argv[4])) if len(sys.argv) > 4 and os.path.exists(sys.argv[4]) else None
    N = NewTags(c, prev)
    os.makedirs(os.path.join(out, "archive"), exist_ok=True)
    make_charts(c, out)
    open(os.path.join(out, "email.html"), "w").write(gmail_safe(build_email(c)))
    open(os.path.join(out, "index.html"), "w").write(build_hq(c, "logos/", N))
    open(os.path.join(out, "archive", f'{c["date"]}.html'), "w").write(build_hq(c, "../logos/", N))
    open(os.path.join(out, "email_short.html"), "w").write(gmail_safe(build_email_short(c, N)))
    hq = str(c.get("hq_url", "")).rstrip("/")
    if hq.startswith("https://") and "claude.ai" not in hq:
        urls = [(hq + "/", c["date"])] + [(f"{hq}/archive/{d}.html", d) for d in (a[0] for a in c.get("archive", []))]
        open(os.path.join(out, "sitemap.xml"), "w").write(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"<url><loc>{e(u)}</loc><lastmod>{e(d)}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
        # Kit cannot attach an inline image, so the Kit copy loads the logo from the site.
        open(os.path.join(out, "email_kit.html"), "w").write(kit_safe(gmail_safe(build_email_short(c, N))).replace("cid:att0", hq + "/logos/c-bears.png"))
    c["_new"] = N.save()
    os.makedirs(os.path.join(out, "data"), exist_ok=True)
    json.dump(c, open(os.path.join(out, "data", "latest.json"), "w"), ensure_ascii=False, indent=1)
    print("built", out, "| NEW tags:", ("on, " + str(sum(N.counts.values())) + " items since " + N.since) if N.on else "off")


if __name__ == "__main__":
    main()
