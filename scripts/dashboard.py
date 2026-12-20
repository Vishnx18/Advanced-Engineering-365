import json
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parents[1]
read=lambda name:json.loads((root/name).read_text())
progress=read("progress.json")
history=read("project-history.json")
learning=read("learning-progress.json")
html="""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Advanced Engineering 365</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:5vw;max-width:1250px;font:16px/1.55 system-ui;color:#133446;background:#f1f6f6}
h1{font-size:clamp(30px,5vw,58px);letter-spacing:-.05em;line-height:1.1;margin:12px 0}
h2{letter-spacing:-.03em;margin:8px 0}small{color:#067469;font:700 12px monospace;letter-spacing:1px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:30px 0}
article,section{border:1px solid #d3e3e4;border-radius:15px;padding:22px;background:white;margin-bottom:14px}
strong{font-size:30px;display:block}a{color:#006c63;text-underline-offset:4px;margin-right:14px;line-height:2.1;display:inline-block}
header{background:#112f43;color:white;padding:30px;border-radius:15px}header small{color:#61dad2}
p{margin:8px 0}.hint{color:#526b77;font-size:14px}
</style><header><small>VISHNU KARTHICK PANDIAN C &nbsp; / &nbsp; MECHANICAL ENGINEERING</small>
<h1>Advanced Engineering 365</h1>Amrita Vishwa Vidyapeetham · Coimbatore</header><div class="grid">"""
for value,label in [(str(len(history))+" / 365","Verified local milestones"),
    (progress["public_ci_verified"],"Published with green CI"),
    (str(len(progress["flagships"]))+" / 12","Integrated flagships"),
    (len(learning["confirmed_activities"]),"Confirmed learning tasks")]:
    html+=f"<section><strong>{value}</strong>{label}</section>"
html+='</div><nav><a href="ROADMAP.md">Roadmap</a><a href="flagship-projects/README.md">Flagships</a><a href="learning-progress.json">Learning log</a><a href="monthly-reports/README.md">Reviews</a></nav>'
for r in reversed(history):
    name=escape(r["name"])
    base="../"+name+"/"
    html+=f"""<article><small>DAY {r['day']:03} · {escape(r['category'])} · {escape(r['date'])}</small>
    <h2>{name}</h2><p>{escape(' · '.join(r['technologies']))}</p>
    <p><b>{r['tests']} local tests passed</b> · {escape(r['metrics'])}</p>
    <p class="hint">Remote CI {escape(r['ci'])} · Browser {escape(r.get('browser','n/a'))} · AI-assisted</p>"""
    if r.get("live_url"):
        html+=f'<a href="{escape(r["live_url"])}">Live study</a>'
        html+=f'<p class="hint">Vercel {escape(r["vercel"])} · Supabase {escape(r["supabase"])}</p>'
    if r.get("commit_url"):
        html+=f'<a href="{escape(r["commit_url"])}">Verified commit</a>'
        html+=f'<a href="https://github.com/Vishnx18/{name}">Public project</a>'
        if r.get("workflow"):
            html+=f'<a href="{escape(r["workflow"])}">CI evidence</a>'
        html+='<br><small>EXTRACTED FILES</small><br>'
    for label,path in [('Open app',r.get("app")),('Demo',r.get("demo")),('Research report',r.get("paper")),
                       ('Architecture','ARCHITECTURE.md'),('Interview','INTERVIEW.md'),('Learn','LEARN.md')]:
        if path:
            html+=f'<a href="{base}{escape(path)}">{label}</a>'
    html+=f'<a href="{escape(r["report"])}">Daily report</a></article>'
html+='<p class="hint">Local milestones and published releases are counted separately. Open the local links after extracting the master and project directories together.</p></html>'
(root/"index.html").write_text(html)
