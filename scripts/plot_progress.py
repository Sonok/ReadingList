#!/usr/bin/env python3
"""Render progress.png, the interactive index.html, and the README progress table from progress.csv.

progress.csv rows: date,book,done,total. Units per book are in BOOKS below (pages, items, or questions). The green book baseline (30 of 191 as of 2026-10-03) is an
estimate from problems done in ch 2 and 4 plus ch 1 and 3.1; forward progress is logged by page.
Run after appending a row:  python3 scripts/plot_progress.py
"""
from urllib.parse import quote
import csv
import html
import json
import re
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
CSV, PNG, README = ROOT / "progress.csv", ROOT / "progress.png", ROOT / "README.md"
LOG, PAGE, TEMPLATE = ROOT / "log.md", ROOT / "index.html", ROOT / "scripts" / "chart_template.html"
# log.md section heading for each charted book, used to attach that day's note to its point on the interactive chart.
LOG_HEADINGS = {
    "The C Programming Language (K&R)": "K&R",
    "A Tour of C++": "A Tour of C++",
    "Competitive Programmer's Handbook": "CP Handbook",
    "Designing Data-Intensive Applications": "DDIA",
    "An Interview Primer for Quantitative Finance": "Quant Primer",
    "Computer Systems: A Programmer's Perspective": "CS:APP",
}

# Fixed categorical order and hue per book; never reassigned when a book is added or finished.
# Hue #1baf7a belonged to a book since removed; leave it unused.
BOOKS = [
    ("K&R", "#2a78d6", "pages"),
    ("A Tour of C++", "#eb6834", "pages"),
    ("CP Handbook", "#9a5bd9", "pages"),  # 279-page copy; read from the start, baseline page 24 (corrected 2026-10-16)
    ("DDIA", "#eda100", "pages"),  # from 2026-12-11: the selective plan in tracks/tech.md, 374 pages, counted as pages read; earlier rows are page numbers out of about 600
    ("Quant Primer", "#d6336c", "items"),  # Bester, An Interview Primer for Quantitative Finance: 39 questions (41 numbered minus R questions 3 and 36) + 19 reading sections = 58 items (switched from 92 pages on 2026-10-18)
    ("TraderMath", "#0e9aa7", "problems"),  # coding problems linked from the two developer courses: Programming for Quantitative Developers (81) + Systems Programming for Trading (66), 10 shared = 137 distinct (counted 2026-12-08)
    ("CS:APP", "#7c9a1e", "pages"),  # the selective plan in tracks/systems.md: 572 pages, counted as pages read, not page number
]
TEXT, TEXT2, GRID = "#1f1f1e", "#5f5e58", "#e6e5e0"
# Labeled date ranges drawn as a shaded band behind the lines: (first day, last day, label).
# A day inside a band is not a reading day: the rolling averages and finish dates below leave it out (see counted, ahead).
BANDS = [(date(2026, 10, 19), date(2026, 11, 11), "Interview prep"),
         (date(2026, 11, 27), date(2026, 12, 3), "Sick → onsite"),
         (date(2026, 12, 17), date(2026, 12, 17), "Interview"),
         (date(2026, 12, 22), date(2027, 1, 20), "Interview period")]
BAND = "#f4f3ef"

series = defaultdict(list)
with CSV.open() as f:
    for row in csv.DictReader(f):
        series[row["book"]].append((date.fromisoformat(row["date"]), int(row["done"]), int(row["total"])))
for k, v in series.items():
    # One point per day: keep the highest value logged that day.
    byday = {}
    for d, done, total in v:
        if d not in byday or done > byday[d][0]:
            byday[d] = (done, total)
    series[k] = sorted((d, done, total) for d, (done, total) in byday.items())

# The day rolls over at 4 a.m., not midnight: reading done after midnight belongs to the evening it continues,
# and the chart should not open a new, empty day while that session is still going.
today = (datetime.now() - timedelta(hours=4)).date()
plt.rcParams["font.family"] = ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(9, 4.6), dpi=200)
fig.patch.set_facecolor("white")
ax.set_facecolor("white")
handles, labels, latest = [], [], {}
for name, color, _ in BOOKS:
    pts = series.get(name)
    if not pts:
        continue
    xs = [p[0] for p in pts] + [today]
    ys = [100 * p[1] / p[2] for p in pts]
    ys.append(ys[-1])  # carry the latest value to today
    latest[name] = ys[-1]
    ax.plot(xs, ys, color=color, lw=2, solid_joinstyle="round", solid_capstyle="round", zorder=3)
    # One marker per series, at its current value, ringed in the surface color so overlapping ends stay legible.
    (dot,) = ax.plot([today], [ys[-1]], "o", color=color, ms=7.5, mec="white", mew=2, zorder=4, clip_on=False)
    handles.append(dot)
    labels.append(f"{name}  {ys[-1]:.0f}%")

# The leader gets a value label at its line end; the legend row carries every book's value.
leader = max(latest, key=latest.get)
top = latest[leader]
ax.set_ylim(0, min(100, (int(top // 10) + 2) * 10))  # headroom above the leader; grows toward 100 as books finish
x0, x1 = ax.get_xlim()  # matplotlib date numbers (float days)
xt = mdates.date2num(today)
ax.set_xlim(x0, xt + (xt - x0) * 0.07)
ax.annotate(f"{top:.0f}%", (xt, top), xytext=(9, 0), textcoords="offset points", va="center",
            fontsize=11, fontweight="bold", color=TEXT, annotation_clip=False)

for b0, b1, text in BANDS:
    # Half a day of padding each side, so a band covers its whole first and last day and a one-day band has width.
    # Clipped to the visible dates, so a band that runs past today is labeled inside the chart.
    lo, hi = max(mdates.date2num(b0) - 0.5, ax.get_xlim()[0]), min(mdates.date2num(b1) + 0.5, ax.get_xlim()[1])
    if hi <= lo:
        continue
    ax.axvspan(lo, hi, color=BAND, lw=0, zorder=0.5)
    ax.text((lo + hi) / 2, ax.get_ylim()[1] * 0.955, text, ha="center", va="center",
            fontsize=9, color=TEXT2, zorder=2)

ax.yaxis.set_major_locator(plt.MultipleLocator(10 if ax.get_ylim()[1] <= 60 else 20))
ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=2))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %-d"))
ax.grid(axis="y", color=GRID, lw=0.8, zorder=0)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=TEXT2, labelsize=9, length=0, pad=6)

fig.subplots_adjust(left=0.065, right=0.965, top=0.74, bottom=0.09)
fig.text(0.02, 0.94, "Reading progress", fontsize=14, fontweight="bold", color=TEXT, va="center")
fig.text(0.02, 0.875, "Percent of each book complete", fontsize=10, color=TEXT2, va="center")
fig.legend(handles, labels, loc="center left", bbox_to_anchor=(0.008, 0.795), ncol=len(handles), frameon=False,
           fontsize=9, labelcolor=TEXT, handletextpad=0.1, columnspacing=0.9, borderaxespad=0, borderpad=0)
fig.savefig(PNG, facecolor="white")

# Interactive page: the same series plus each day's note from log.md, injected into the template.
notes, book = defaultdict(dict), None
for line in LOG.read_text().splitlines():
    if line.startswith("## "):
        book = LOG_HEADINGS.get(line[3:].strip())
    elif book and (m := re.match(r"- (\d{4}-\d{2}-\d{2}): (.*)", line)):
        notes[book][m.group(1)] = m.group(2)
payload = {"today": today.isoformat(),
           "build": datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"),  # lets an open page notice a newer copy
           "bands": [{"from": b0.isoformat(), "to": b1.isoformat(), "label": html.escape(text)} for b0, b1, text in BANDS],
           "books": [
    {"name": name, "color": color, "unit": unit, "points": [
        {"d": d.isoformat(), "done": done, "total": total, "note": html.escape(notes[name].get(d.isoformat(), ""))}
        for d, done, total in series.get(name, [])]}
    for name, color, unit in BOOKS]}
for b in payload["books"]:
    b["name"] = html.escape(b["name"])
PAGE.write_text(TEMPLATE.read_text().replace("/*DATA*/", json.dumps(payload).replace("</", "<\\/")))

# README table between markers: sorted by last logged progress, with two estimated finish dates for each book,
# one at the pace of the last 7 days and one at the pace of the last 30 days.
# Estimate: page-count books are read one after another in FINISH_ORDER at the rolling pace (pages gained across
# all page-count books in the window, divided by its days). Books counted in other units need their own progress
# inside the window to get a date. A row where a book's total changed is a re-baseline: the new total is not
# progress, but a rise in the done count on that row still is (see gains).
# Days inside a band (interviews, illness) are left out. A window is the last 7 or 30 days outside the bands, so
# pages logged on a band day count as progress but not toward the pace, and the pace holds still through a band.
# A finish date is counted forward the same way, over days outside the bands.
PACE_WINDOWS = (7, 30)
FINISH_ORDER = ["K&R", "A Tour of C++", "CS:APP", "DDIA", "CP Handbook"]  # reading priority, edit as plans change
units = {name: unit for name, _, unit in BOOKS}


def gains(pts):
    """(date, amount) for each logged increase; a book's first row counts if it starts above zero.

    A re-baseline (a row whose total differs from the one before) carries the done count over, so a plan that
    changes on a day without reading adds nothing. A plan that changes on a day with reading has one row, the
    day's count with the new total, and the rise in the count is that day's reading.
    """
    out = [(pts[0][0], pts[0][1])] if pts[0][1] > 0 else []
    for (_, d0, _), (day, d1, _) in zip(pts, pts[1:]):
        if d1 > d0:
            out.append((day, d1 - d0))
    return out


def off(day):
    """True for a day inside a band."""
    return any(first <= day <= last for first, last, _ in BANDS)


def counted(window):
    """The last `window` days outside the bands, today included when it is one of them."""
    days, day = set(), today
    while len(days) < window:
        if not off(day):
            days.add(day)
        day -= timedelta(days=1)
    return days


def ahead(n):
    """The date n whole days after today, stepping over the band days still to come."""
    day = today
    for _ in range(int(n)):
        day += timedelta(days=1)
        while off(day):
            day += timedelta(days=1)
    return day


def estimate(window):
    """(pages a day, {book: finish date}) at the pace of the last `window` days outside the bands."""
    days = counted(window)
    recent = {n: sum(g for day, g in gains(pts) if day in days) for n, pts in series.items()}
    pace = sum(v for n, v in recent.items() if units.get(n) == "pages") / window
    finish, queued = {}, 0
    if pace > 0:
        for n in FINISH_ORDER:
            if n in series:
                queued += series[n][-1][2] - series[n][-1][1]
                finish[n] = ahead(queued / pace)
    for n, pts in series.items():
        if units.get(n) != "pages" and recent.get(n, 0) > 0:
            finish[n] = ahead((pts[-1][2] - pts[-1][1]) / (recent[n] / window))
    return pace, finish


estimates = [estimate(w) for w in PACE_WINDOWS]
last = {n: (gains(pts)[-1][0] if gains(pts) else None) for n, pts in series.items()}

rows = ["| Book | Progress | | Unit | Last logged | " + " | ".join(f"Finish, {w}-day rolling avg" for w in PACE_WINDOWS) + " |",
        "|---|---|---|---|---|" + "---|" * len(PACE_WINDOWS)]
order = [n for n, _, _ in BOOKS if n in series]
order.sort(key=lambda n: last[n] or date.min, reverse=True)  # stable: ties keep the BOOKS order
for name in order:
    d, done, total = series[name][-1]
    pct = 100 * done / total
    bar = "█" * round(pct / 5) + "░" * (20 - round(pct / 5))
    logged = f"{last[name]:%b %-d, %Y}" if last[name] else "not started"
    ests = " | ".join("done" if done >= total else (f"{fin[name]:%b %-d, %Y}" if name in fin else "no recent pace")
                      for _, fin in estimates)
    link = f"[{name}](https://sonok.github.io/ReadingList/#{quote(name)})"  # opens the chart on this book alone
    rows.append(f"| {link} | `{bar}` | {pct:.0f}% | {done} of {total} {units[name]} | {logged} | {ests} |")
rows.append("")
paces = " and ".join(f"{pace:.1f} pages a day over the last {w} days" for w, (pace, _) in zip(PACE_WINDOWS, estimates))
rows.append(f"Each book name opens its own chart. Sorted by last logged. The two finish dates use rolling averages: {paces}, "
            "counting only days outside the chart's shaded bands. A finish date also skips the band days still ahead. "
            f"Both assume the page-count books are read in this order: {', '.join(FINISH_ORDER)}.")
block = "\n".join(rows)
text = README.read_text()
new = re.sub(r"(<!-- progress:start -->\n).*?(<!-- progress:end -->)", lambda m: m.group(1) + block + "\n" + m.group(2), text, flags=re.S)
if new != text:
    README.write_text(new)
print(block)
