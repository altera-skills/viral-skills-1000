#!/usr/bin/env python3
"""Code Birthdays: find files/TODOs whose birth date matches today (local git only).

Usage: python3 code_birthdays.py [repo_path] [--date YYYY-MM-DD] [--out DIR]
Outputs birthdays.json and birthday-card.html in the out dir (default: current dir).
No network. No author names or emails are read or printed.
"""
import argparse, html, json, re, subprocess, sys
from datetime import date, timedelta
from pathlib import Path

SECRET_RE = re.compile(r"(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|password\s*[:=]|api[_-]?key\s*[:=])", re.I)

def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"git failed: {r.stderr.strip()[:200]}")
    return r.stdout

def clean(text):
    return "[redacted]" if SECRET_RE.search(text or "") else (text or "").strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=".")
    ap.add_argument("--date", default=None)
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    today = date.fromisoformat(a.date) if a.date else date.today()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

    # file first-seen dates (additions only), subjects for life facts
    log = git(repo, "log", "--diff-filter=A", "--date=short", "--pretty=format:%ad|%s", "--name-only")
    files = {}
    cur_date, cur_subj = None, ""
    for line in log.splitlines():
        if "|" in line and re.match(r"^\d{4}-\d{2}-\d{2}\|", line):
            cur_date, cur_subj = line.split("|", 1)
        elif line.strip() and cur_date:
            f = line.strip()
            if f not in files or cur_date < files[f]["born"]:
                files[f] = {"born": cur_date, "born_subject": clean(cur_subj)}
    # change counts per file
    counts = {}
    for line in git(repo, "log", "--pretty=format:", "--name-only").splitlines():
        if line.strip():
            counts[line.strip()] = counts.get(line.strip(), 0) + 1
    # current line counts
    def line_count(f):
        p = repo / f
        try:
            return len(p.read_text(errors="ignore").splitlines()) if p.is_file() else None
        except OSError:
            return None

    def age_years(born):
        b = date.fromisoformat(born)
        return today.year - b.year - ((today.month, today.day) < (b.month, b.day))

    window = {(today + timedelta(days=d)).strftime("%m-%d") for d in range(8)}
    birthdays = []
    for f, info in files.items():
        born = date.fromisoformat(info["born"])
        md = born.strftime("%m-%d")
        if md in window and born.year < today.year:
            days_until = ((date(today.year, born.month, born.day) - today).days) % 365
            birthdays.append({
                "file": f, "name": Path(f).name, "born": info["born"],
                "age_years": age_years(info["born"]), "days_until": days_until,
                "changes": counts.get(f, 0), "lines_now": line_count(f),
                "born_subject": info["born_subject"],
                "wish": "Add one test for its oldest behaviour." if counts.get(f, 0) >= 3 else "Write the one-line doc it never got.",
            })
    birthdays.sort(key=lambda b: (b["days_until"], -b["age_years"]))
    result = {"date": today.isoformat(), "repo": repo.name, "birthdays": birthdays,
              "files_scanned": len(files)}
    (out / "birthdays.json").write_text(json.dumps(result, indent=1))

    top = birthdays[0] if birthdays else None
    if top:
        when = "turns" if top["days_until"] == 0 else f"turns {top['age_years']+1} in {top['days_until']} day(s) - currently"
        card_body = f"""<div class="age">{top['age_years']}</div>
<div class="name">{html.escape(top['name'])}</div>
<p>{when} {top['age_years']} today. Born {top['born']} in commit &ldquo;{html.escape(top['born_subject'])}&rdquo;.</p>
<p>Changed {top['changes']} times. Lines now: {top['lines_now']}.</p>
<p class="wish">Birthday wish: {html.escape(top['wish'])}</p>"""
    else:
        card_body = "<p>No code birthdays in the next 7 days. The repo is young, or very disciplined.</p>"
    card = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Code Birthdays</title>
<style>body{{font-family:system-ui,sans-serif;background:#14101f;color:#f5f0ff;display:flex;justify-content:center;padding:24px}}
.card{{width:540px;background:#221a3d;border:2px solid #8b6ff0;border-radius:24px;padding:32px;text-align:center}}
.age{{font-size:110px;font-weight:800;color:#ffd166;line-height:1}}
.name{{font-size:30px;font-weight:700;margin:8px 0}}
.wish{{background:#ffd166;color:#241a00;border-radius:12px;padding:12px;font-weight:600}}
.tag{{letter-spacing:3px;color:#b9a7ff;font-size:13px}}</style></head>
<body><div class="card"><div class="tag">CODE BIRTHDAYS - {today.isoformat()}</div>{card_body}
<p class="tag">Made locally by /code-birthdays. No authors named.</p></div></body></html>"""
    (out / "birthday-card.html").write_text(card)
    print(json.dumps(result, indent=1))

if __name__ == "__main__":
    main()
