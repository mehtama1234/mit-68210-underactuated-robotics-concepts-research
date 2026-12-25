#!/usr/bin/env python3
"""Build the local-only Signal Desk editorial reader from Why-Ladder packets and control simulation results."""
from __future__ import annotations

import hashlib
import html
import json
from collections import Counter
from pathlib import Path

import artwork

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
PACKETS_DIR = ROOT / "analysis" / "why-ladder"
META_PATH = ROOT / "course_meta.json"
EXP_SUMMARY = ROOT / "experiments" / "results" / "summary.json"


def esc(s: object) -> str:
    return html.escape(str(s or ""), quote=True)


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


READER_CSS = """/* Local-only Signal Desk Reader layered on kit tokens. Colours are kit tokens, so dark mode follows the system. */
body {
  margin: 0;
  font-family: var(--font-body, "Source Serif 4", Georgia, serif);
  background: var(--page);
  color: var(--ink);
  line-height: 1.65;
  font-size: 17px;
}
a { color: var(--ink); }
.sd-nav {
  position: sticky;
  top: 0;
  z-index: 40;
  display: flex;
  flex-wrap: wrap;
  gap: 0.25rem 1rem;
  justify-content: space-between;
  align-items: center;
  padding: 0.25rem 1.25rem;
  background: var(--page);
  border-bottom: 1px solid var(--line);
  font-family: var(--font-label, "IBM Plex Sans Condensed", system-ui, sans-serif);
}
.sd-nav a { display: inline-flex; align-items: center; min-height: 44px; color: inherit; text-decoration: underline; text-underline-offset: 3px; margin-right: 1rem; font-weight: 600; font-size: 15px; }
.sd-brand { font-family: var(--font-display, "Fraunces", Georgia, serif); font-weight: 700; font-size: 1.05rem; }
.sd-brand a { text-decoration: none; }
.sd-hero {
  background: var(--espresso);
  color: var(--on-espresso);
  padding: 2.6rem 0 2.4rem;
}
.sd-wrap { max-width: 1120px; margin: 0 auto; padding: 0 1.25rem; box-sizing: border-box; }
.sd-first { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: 2rem; align-items: center; }
.sd-first .art-fig { color: var(--ink); }
.sd-first--wide { grid-template-columns: minmax(0, 1fr); gap: 1.6rem; }
@media (max-width: 900px) { .sd-first { grid-template-columns: minmax(0, 1fr); } }
.sd-kicker {
  font-family: var(--font-label, system-ui, sans-serif);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: 14px;
  color: var(--on-espresso-muted, var(--on-espresso));
  margin-bottom: 0.5rem;
}
.sd-hero h1 {
  font-family: var(--font-display, "Fraunces", Georgia, serif);
  font-size: clamp(1.9rem, 3.6vw, 2.9rem);
  line-height: 1.15;
  margin: 0.25rem 0 0.85rem;
  display: flex; gap: 0.6rem; align-items: center;
}
.sd-hero h1 .art-ic--lg { width: 44px; height: 44px; color: var(--ink); }
.sd-hero .sd-lead { font-size: 1.12rem; max-width: 760px; color: var(--on-espresso); }
.sd-hero .sd-ask { font-style: italic; font-size: 1.05rem; max-width: 760px; color: var(--on-espresso-muted, var(--on-espresso)); }
.sd-hero a { color: var(--on-espresso); }
.sd-stats {
  display: grid;
  max-width: 760px;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 0.75rem;
  margin-top: 1.4rem;
}
.sd-stat {
  border: 1px solid var(--espresso-rule, var(--on-espresso-muted));
  border-radius: 6px;
  padding: 0.7rem 0.9rem;
}
.sd-stat strong { display: block; font-size: 1.5rem; font-family: var(--font-display, Georgia, serif); color: var(--on-espresso); }
.sd-stat span { font-size: 14px; font-family: var(--font-label, system-ui, sans-serif); color: var(--on-espresso-muted, var(--on-espresso)); }
.sd-section { padding: 2.4rem 0; border-bottom: 1px solid var(--line); }
.sd-section h2 {
  font-family: var(--font-display, "Fraunces", Georgia, serif);
  font-size: 1.6rem;
  margin: 0 0 1rem;
}
.sd-steps { margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0.9rem; counter-reset: st; }
.sd-steps li { background: var(--paper); border: 1px solid var(--line); border-radius: 6px; padding: 1rem 1.1rem; counter-increment: st; }
.sd-steps li b { display: block; font-family: var(--font-label, system-ui, sans-serif); font-size: 15px; }
.sd-steps li b::before { content: counter(st) ". "; }
.sd-steps li span { font-size: 15px; color: var(--muted); }
.sd-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 1.1rem; }
.sd-card {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 1.15rem 1.25rem;
  text-decoration: none;
  color: inherit;
  display: block;
}
.sd-card:hover { border-color: var(--ink); }
.sd-card__top { display: flex; align-items: center; gap: 0.7rem; justify-content: space-between; }
.sd-pill {
  display: inline-block;
  font-family: var(--font-label, system-ui, sans-serif);
  font-size: 14px;
  letter-spacing: 0.04em;
  padding: 0.12rem 0.55rem;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--page);
  color: var(--ink);
  margin-bottom: 0.45rem;
}
.sd-card h3 { font-family: var(--font-display, Georgia, serif); margin: 0.4rem 0 0.5rem; font-size: 1.15rem; }
.sd-card p { margin: 0; font-size: 16px; color: var(--muted); }
.sd-topics { background: var(--paper); border-bottom: 1px solid var(--line); }
.sd-topics ul { list-style: none; margin: 0; padding: 0.3rem 0; display: flex; flex-wrap: wrap; gap: 0.1rem 1.1rem; }
.sd-topics a { display: inline-flex; align-items: center; gap: 0.45rem; min-height: 44px; font-family: var(--font-label, system-ui, sans-serif); font-size: 15px; color: var(--ink); }
.sd-topics a[aria-current] { font-weight: 700; text-decoration-thickness: 2px; }
.sd-box {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 1.25rem 1.4rem;
  margin-bottom: 1.2rem;
}
.sd-box h3 { margin-top: 0; }
.sd-rung { border-left: 3px solid var(--ink); padding-left: 0.9rem; margin: 0.85rem 0; }
.sd-rung-label {
  font-family: var(--font-label, system-ui, sans-serif);
  font-size: 14px;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink);
  font-weight: 700;
}
.sd-table-wrap { overflow-x: auto; }
.sd-table { width: 100%; border-collapse: collapse; font-size: 15px; }
.sd-table th, .sd-table td { text-align: left; padding: 0.55rem 0.7rem; border-bottom: 1px solid var(--line); }
.sd-table th { font-family: var(--font-label, system-ui, sans-serif); font-size: 14px; text-transform: uppercase; letter-spacing: 0.04em; }
code { overflow-wrap: anywhere; }
.sd-footer { background: var(--espresso); color: var(--on-espresso); padding: 2rem 1.5rem; font-family: var(--font-label, system-ui, sans-serif); font-size: 15px; }
.sd-footer a { color: var(--on-espresso); }
.sd-btn {
  font-family: var(--font-label, system-ui, sans-serif);
  font-size: 15px;
  min-height: 44px;
  border: 1px solid currentColor;
  background: transparent;
  color: inherit;
  border-radius: 6px;
  padding: 0.3rem 0.8rem;
  cursor: pointer;
}
"""


def page_shell(title: str, meta: dict, body: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)} — {esc(meta["short_title"])}</title>
  <link rel="stylesheet" href="kit/tokens.css">
  <link rel="stylesheet" href="reader.css">
  <link rel="stylesheet" href="art.css">
</head>
<body>
  <nav class="sd-nav">
    <div class="sd-brand"><a href="index.html">{esc(meta["short_title"])}</a></div>
    <div>
      <a href="index.html">Start</a>
      <a href="experiments.html">Physics Experiments</a>
      <a href="sources.html">Pinned Sources</a>
      <button class="sd-btn" id="themeToggle" type="button">Theme</button>
    </div>
  </nav>
  {body}
  <footer class="sd-footer">
    <div class="sd-wrap">
      <strong>{esc(meta["title"])}</strong> · Source-pinned first-principles research.
      All draft briefs remain <code>draft_awaiting_meaning_review</code> (<code>claims_allowed: false</code>) until human Meaning Review.
    </div>
  </footer>
  <script>
    (function () {{
      var btn = document.getElementById("themeToggle");
      var root = document.documentElement;
      var saved = localStorage.getItem("sd-theme");
      if (saved === "dark" || saved === "light") root.setAttribute("data-theme", saved);
      btn.addEventListener("click", function () {{
        var now = root.getAttribute("data-theme") || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
        var cur = now === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", cur);
        localStorage.setItem("sd-theme", cur);
      }});
    }})();
  </script>
</body>
</html>
"""


def pipeline_steps(packet_count: int, exp_count: int) -> str:
    steps = [
        ("Pinned Sources", "Official lectures &amp; chapters, SHA-256 verified on disk"),
        ("5-Rung Why-Ladder", "Everyday puzzles traced down to six physical limits"),
        ("Physics Experiments", "Reproducible simulations testing each control rule"),
        ("Meaning Review", "Human gate + transfer, atlas-ready graph"),
    ]
    return '<ol class="sd-steps">' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in steps) + "</ol>"


# One line icon and one house drawing for each packet. The drawings come from the house course boards
# (see art/); none of them carries a number, so each is labelled Illustrative.
TOPIC_ART = {
    "energy-shaping-pendulum-swingup": ("swing", "Unit1Fig1", "art-1",
        "A small pendulum pushed along its swing adds one block of energy on each pass. The stack rises toward the dotted upright level."),
    "passive-dynamic-walking-limit-cycles": ("walker", "Unit1Fig2", "art-1",
        "A walker's steps form a loop on the floor. A bump inside the dotted zone dies away. A bump outside it ends in the pothole."),
    "curse-of-dimensionality-dynamic-programming": ("grid", "Unit2Hero", "art-2",
        "One axis needs a short row of cells. Two axes need a flat grid. Three axes need a solid block, far larger than the grid."),
    "lqr-linearization-and-riccati-feedback": ("tangent", "Unit2Fig2", "art-2",
        "A straight line touches the real curve at the upright point. The two agree near upright and part at a large tilt."),
    "lyapunov-region-of-attraction": ("bowl", "Unit3Hero", "art-3",
        "Paths from four starts inside the rim run down to the target at the bottom of the bowl. A start outside the rim runs away."),
    "direct-collocation-trajectory-optimization": ("pins", "Unit3Fig2", "art-3",
        "Top: one long aim from the start drifts far off by the end. Bottom: pinned checkpoints joined by links keep each error local."),
}
HOME_CAPTION = ("A pendulum on a post with a weak motor at its base. The dotted path swings wider on each pass until the "
                "ball reaches the top. There a balancing rule takes over.")


def topic_nav(packets: list[dict], current: str = "") -> str:
    items = []
    for p in packets:
        ic = TOPIC_ART.get(p["_slug"], ("swing",))[0]
        cur = ' aria-current="page"' if p["_slug"] == current else ""
        items.append(f'<li><a href="packet-{esc(p["_slug"])}.html"{cur}>{artwork.icon(ic)}{esc(p["title"])}</a></li>')
    return f'<nav class="sd-topics" aria-label="Topics"><div class="sd-wrap"><ul>{"".join(items)}</ul></div></nav>'


def main() -> int:
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    packets = []
    for p in sorted(PACKETS_DIR.glob("*.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        data["_slug"] = p.stem
        packets.append(data)

    exp_data = json.loads(EXP_SUMMARY.read_text(encoding="utf-8")) if EXP_SUMMARY.exists() else {"experiments": []}
    experiments = exp_data.get("experiments", [])
    limits = Counter(p["why_ladder"]["fundamental_limit"] for p in packets)

    SITE.mkdir(parents=True, exist_ok=True)
    (SITE / "reader.css").write_text(READER_CSS, encoding="utf-8")
    (SITE / "art.css").write_text(artwork.css(), encoding="utf-8")

    cards = []
    for p in packets:
        mml = p["mml"]
        ic = TOPIC_ART.get(p["_slug"], ("swing",))[0]
        cards.append(f"""<a class="sd-card" href="packet-{esc(p['_slug'])}.html">
  <div class="sd-card__top"><span class="sd-pill">{esc(p['why_ladder']['fundamental_limit'])}</span>{artwork.icon(ic, big=True)}</div>
  <h3>{esc(p['title'])}</h3>
  <p>{esc(mml['question_and_purpose'])}</p>
</a>""")

    index_body = f"""
  <header class="sd-hero">
    <div class="sd-wrap sd-first sd-first--wide">
     <div>
      <div class="sd-kicker">{esc(meta["institution"])} · {esc(meta["term"])}</div>
      <h1>{esc(meta["title"])}</h1>
      <p class="sd-lead">These are study notes on {esc(meta["title"])}, built from the contents page of the official course notes. They are for readers who want to know how people, birds and agile robots move with fewer motors than joints. You will learn how a controller adds energy to a swing, checks that a motion settles, and plans a path within the robot's limits.</p>
      <p class="sd-ask">{esc(meta["hero_question"])}</p>
      <div class="sd-stats">
        <div class="sd-stat"><strong>35%</strong><span>Torque cap vs. gravity (energy shaping swings to 180°)</span></div>
        <div class="sd-stat"><strong>273.3×</strong><span>6s single-shooting sensitivity vs. 1.04× collocation</span></div>
        <div class="sd-stat"><strong>V ≤ 0.52</strong><span>Certified Lyapunov recovery bowl</span></div>
        <div class="sd-stat"><strong>d = 5</strong><span>Grid dimension where dense DP hits 1 GB RAM</span></div>
      </div>
     </div>
     {artwork.figure("Unit1Hero", "art-1", "Swing up with a weak motor", "Illustrative", HOME_CAPTION)}
    </div>
  </header>
  <main class="sd-wrap">
    <section class="sd-section">
      <h2>First-Principles Pipeline</h2>
      {pipeline_steps(len(packets), len(experiments))}
    </section>
    <section class="sd-section">
      <h2>Six Ways Robots Master Gravity and Momentum</h2>
      <div class="sd-grid">{''.join(cards)}</div>
    </section>
  </main>
"""
    (SITE / "index.html").write_text(page_shell("Start", meta, index_body), encoding="utf-8")

    for p in packets:
        wl = p["why_ladder"]
        mml = p["mml"]
        prov = p["provenance"]
        terms_html = "".join(
            f"<tr><td><strong>{esc(t['term'])}</strong></td><td>{esc(t['plain_meaning'])}</td></tr>"
            for t in mml["precise_terms"]
        )
        spans_html = "".join(f"<li><code>{esc(s)}</code></li>" for s in mml["evidence"]["source_spans"])
        ic, art_name, scope, caption = TOPIC_ART[p["_slug"]]
        fig = artwork.figure(art_name, scope, "The mechanism, drawn", "Illustrative", caption)
        wide = " sd-first--wide" if art_name.endswith("Hero") else ""
        pkt_body = f"""
  <header class="sd-hero">
    <div class="sd-wrap sd-first{wide}">
     <div>
      <div class="sd-kicker">{esc(p["id"])} · {esc(wl["fundamental_limit"])}</div>
      <h1>{artwork.icon(ic, big=True)}<span>{esc(p["title"])}</span></h1>
      <p class="sd-lead">{esc(mml["question_and_purpose"])}</p>
     </div>
     {fig}
    </div>
  </header>
  {topic_nav(packets, p["_slug"])}
  <main class="sd-wrap">
    <section class="sd-section">
      <h2>Layer 1 — Everyday Words First</h2>
      <div class="sd-box">
        <p><strong>Everyday words:</strong> {esc(", ".join(mml["everyday_words"]))}</p>
        <p>{esc(mml["layer_1_plain_answer"])}</p>
        <p><strong>What flips the answer:</strong> {esc(mml["answer_changing_condition"])}</p>
      </div>
    </section>
    <section class="sd-section">
      <h2>5-Rung Why-Ladder</h2>
      <div class="sd-box">
        <div class="sd-rung"><div class="sd-rung-label">1. What Changed</div><p>{esc(wl["what_changed"])}</p></div>
        <div class="sd-rung"><div class="sd-rung-label">2. Why It Helps (Mechanism)</div><p>{esc(wl["why_it_helps"])}</p></div>
        <div class="sd-rung"><div class="sd-rung-label">3. Why That Matters ({esc(wl["fundamental_limit"])})</div><p>{esc(wl["why_that_matters"])}</p></div>
        <div class="sd-rung"><div class="sd-rung-label">4. Simple Picture</div><p>{esc(wl["simple_picture"])}</p></div>
        <div class="sd-rung"><div class="sd-rung-label">5. Disproof Test</div><p>{esc(wl["disproof_test"])}</p></div>
      </div>
    </section>
    <section class="sd-section">
      <h2>Layer 2 — Analogy, Boundary &amp; Transfer</h2>
      <div class="sd-box">
        <p><strong>Familiar situation:</strong> {esc(mml["familiar_situation"])}</p>
        <p><strong>What the analogy does not preserve:</strong> {esc(mml["what_analogy_does_not_preserve"])}</p>
        <p><strong>Unfamiliar transfer puzzle:</strong> {esc(mml["transfer"]["unfamiliar_puzzle"])}</p>
        <p><strong>Same mechanism:</strong> {esc(mml["transfer"]["same_mechanism_note"])}</p>
        <p><strong>Strong answer:</strong> {esc(mml["rubric"]["strong"])}</p>
        <p><strong>Partial answer:</strong> {esc(mml["rubric"]["partial"])}</p>
        <p><strong>Misconception:</strong> {esc(mml["rubric"]["misconception"])}</p>
      </div>
    </section>
    <section class="sd-section">
      <h2>Layer 3 — Precise Terms &amp; Pinned Provenance</h2>
      <div class="sd-box">
        <div class="sd-table-wrap"><table class="sd-table"><thead><tr><th>Term</th><th>Plain Meaning</th></tr></thead><tbody>{terms_html}</tbody></table></div>
        <p style="margin-top:1rem;"><strong>Pinned source:</strong> <code>{esc(prov["source"])}</code> (SHA-256: <code>{esc(prov["sha256"][:16])}...</code>, scope: <code>{esc(prov["inspection_scope"])}</code>)</p>
        <p><strong>Review gate:</strong> <code>{esc(p["review_status"])}</code> (<code>claims_allowed: {str(p["claims_allowed"]).lower()}</code>)</p>
        <p><strong>Evidence boundaries:</strong> {esc(mml["evidence"]["evidence_boundaries"])}</p>
        <ul>{spans_html}</ul>
      </div>
    </section>
  </main>
"""
        (SITE / f"packet-{p['_slug']}.html").write_text(page_shell(p["title"], meta, pkt_body), encoding="utf-8")

    exp_blocks = []
    for ex in experiments:
        exp_blocks.append(f"""<div class="sd-box">
  <span class="sd-pill">{esc(ex["limit"])}</span>
  <h3>{esc(ex["title"])}</h3>
  <p>{esc(ex["finding"])}</p>
  {artwork.bars(ex["chart_title"], [{"label": b["label"], "value": b["value"], "display": b["display"], "strong": b.get("highlight")} for b in ex["bars"]], "Simulated", "experiments/results/summary.json, written by experiments/run_all.py", "Bars are drawn to scale from zero.")}
</div>""")
    exp_body = f"""
  <header class="sd-hero">
    <div class="sd-wrap">
      <div class="sd-kicker">Reproducible Physics Simulations</div>
      <h1>Where Brute-Force Control Fails—and Physics Takes Over</h1>
      <p class="sd-lead">Measured local reruns testing the core quantitative mechanisms behind {esc(meta["short_title"])}.</p>
    </div>
  </header>
  <main class="sd-wrap"><section class="sd-section">{''.join(exp_blocks)}</section></main>
"""
    (SITE / "experiments.html").write_text(page_shell("Physics Experiments", meta, exp_body), encoding="utf-8")

    src_rows = []
    for p in packets:
        prov = p["provenance"]
        src_rows.append(
            f"<tr><td>{esc(p['id'])}</td><td><code>{esc(prov['source'])}</code></td>"
            f"<td><code>{esc(prov['sha256'][:16])}...</code></td><td>{esc(p['review_status'])}</td></tr>"
        )
    src_body = f"""
  <header class="sd-hero">
    <div class="sd-wrap">
      <div class="sd-kicker">Primary Course Sources</div>
      <h1>Pinned Sources &amp; Review Gate</h1>
      <p class="sd-lead">Official course URL: <a href="{esc(meta['official_url'])}">{esc(meta['official_url'])}</a></p>
    </div>
  </header>
  <main class="sd-wrap"><section class="sd-section">
    <div class="sd-table-wrap"><table class="sd-table">
      <thead><tr><th>Concept</th><th>Pinned Local Source</th><th>SHA-256</th><th>Review Status</th></tr></thead>
      <tbody>{''.join(src_rows)}</tbody>
    </table></div>
  </section></main>
"""
    (SITE / "sources.html").write_text(page_shell("Pinned Sources", meta, src_body), encoding="utf-8")

    manifest = {"files": {}}
    for f in sorted(SITE.glob("*")):
        if f.is_file() and f.name != "manifest.json":
            manifest["files"][f.name] = sha256_file(f)
    (SITE / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Built Signal Desk site in {SITE} ({len(manifest['files'])} top-level files, {len(packets)} packets)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
