import os
BASE_CSS = '''
      @font-face { font-family: "Plex"; src: url("assets/fonts/plex.woff2") format("woff2"); font-weight: 400; }
      :root { --bg: #f2f2f0; --ink: #1d1d1b; --mute: #9a9a95; --line: #dcdcd8; --card: #ffffff; --acc: #f97029; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1600px; height: 900px; overflow: hidden; background: var(--bg); }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; }
      #stage { position: absolute; inset: 0; background: var(--bg); color: var(--ink); font-family: "Plex", monospace; }
      #as { position: absolute; left: 0; right: 0; top: 136px; text-align: center; font-size: 48px; color: var(--mute); letter-spacing: 0.01em; }
      .card { position: absolute; background: var(--card); border: 2px solid var(--line); border-radius: 20px; }
      .cap { position: absolute; left: 0; right: 0; text-align: center; font-size: 36px; color: var(--mute); }
'''
def page(title, css, body, js, extra_root=''):
    return f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1600, height=900" />
    <title>{title}</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{BASE_CSS}{css}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="8" data-fps="30" data-width="1600" data-height="900">
{extra_root}      <section id="stage" class="clip" data-start="0" data-duration="8" data-track-index="0" data-layout-allow-overflow="true">
{body}      </section>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{js}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''

# ---------- team: 2 -> 5 ----------
CH = 62.4  # Plex Mono advance at 104px
L = 800 - 2.5*CH
team_css = f'''
      .big {{ position: absolute; top: 212px; font-size: 104px; line-height: 1.3; }}
      #n2 {{ left: {L:.0f}px; }} #arrow {{ left: {L+2*CH:.0f}px; opacity: 0; }} #n5 {{ left: {L+4*CH:.0f}px; opacity: 0; }}
      .card {{ top: 520px; width: 232px; height: 144px; margin-left: -116px; padding: 24px 26px; }}
      .card .n {{ font-size: 28px; color: var(--mute); }}
      .bar {{ position: absolute; left: 26px; right: 26px; bottom: 30px; height: 10px; border-radius: 5px; background: #ececea; }}
      .fill {{ position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 5px; background: var(--acc); transform-origin: 0 50%; }}
      .tick {{ position: absolute; left: 75%; top: -8px; bottom: -8px; width: 2px; background: var(--mute); }}
      #capA, #capB {{ top: 730px; }} #capB {{ opacity: 0; }}
'''
SL = [248 + 276*i for i in range(5)]
tb = '''        <div id="as">a design team of</div>
        <div class="big" id="n2">2</div><div class="big" id="arrow">→</div><div class="big" id="n5">5</div>
'''
for i in range(5):
    tb += f'        <div class="card" id="c{i}" style="left: {SL[i]}px"><div class="n">0{i+1}</div><div class="bar"><div class="fill"></div><div class="tick"></div></div></div>\n'
tb += '''        <div class="cap" id="capA">1-week planning</div>
        <div class="cap" id="capB">3-month planning</div>
'''
tj = f'''
      const SHIFT = {SL[2]-SL[0]-138};       // the first two stand centred before the team grows
      const DIGIT = {2*CH:.1f};
      tl.set("#n2", {{ x: DIGIT }}, 0);
      tl.set(["#c0", "#c1"], {{ x: SHIFT }}, 0);
      tl.set(["#c2", "#c3", "#c4"], {{ opacity: 0, y: 24 }}, 0);
      tl.set(".fill", {{ scaleX: 0 }}, 0);

      // 1. two designers, work piles up far past capacity (the bar runs out of the card)
      tl.to(["#c0 .fill", "#c1 .fill"], {{ scaleX: 1.32, duration: 1.3, ease: "power2.in", stagger: 0.1 }}, 0.3);

      // 2. 2 -> 5
      tl.to("#n2", {{ x: 0, duration: 0.6, ease: "expo.inOut" }}, 1.9);
      tl.fromTo("#arrow", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "expo.out" }}, 2.2);
      tl.fromTo("#n5", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "expo.out" }}, 2.35);

      // 3. five designers, the load spreads evenly under capacity
      tl.to(["#c0", "#c1"], {{ x: 0, duration: 0.7, ease: "power3.inOut" }}, 2.6);
      tl.to(["#c2", "#c3", "#c4"], {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out", stagger: 0.08 }}, 3.0);
      tl.to(".fill", {{ scaleX: 0.62, backgroundColor: "#1d1d1b", duration: 0.8, ease: "power3.inOut", stagger: 0.05 }}, 2.6);

      // 4. planning horizon grows
      tl.to("#capA", {{ opacity: 0, y: -16, duration: 0.3, ease: "power2.in" }}, 4.2);
      tl.fromTo("#capB", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }}, 4.4);
      tl.to("#capB", {{ color: "#1d1d1b", duration: 0.3 }}, 4.6);

      // 5. back to the opening frame
      tl.to(["#arrow", "#n5", "#capB", "#c2", "#c3", "#c4"], {{ opacity: 0, duration: 0.4, ease: "power2.in" }}, 7.3);
      tl.to(".fill", {{ scaleX: 0, duration: 0.4 }}, 7.3);
      tl.to("#n2", {{ x: DIGIT, duration: 0.5, ease: "expo.inOut" }}, 7.4);
      tl.to(["#c0", "#c1"], {{ x: SHIFT, duration: 0.5, ease: "power3.inOut" }}, 7.4);
      tl.to("#capA", {{ opacity: 1, y: 0, duration: 0.3 }}, 7.65);
'''
team_css += '''
      :root {{ --bg: #fbe6d6; }} #stage {{ transform: scale(1.06); transform-origin: 50% 50%; }}'''.replace('{{','{').replace('}}','}')
open('/tmp/cov/team/index.html','w').write(page('2 → 5 — cover loop', team_css, tb, tj))

# ---------- mindbox ----------
def strike_w(s): return len(s)*CH + 10
A, B = "weekly tasks", "product thinking"
mb_css = f'''
      #words {{ position: absolute; left: 0; right: 0; top: 212px; height: 150px; overflow: hidden; }}
      .word {{ position: absolute; left: 0; right: 0; text-align: center; font-size: 104px; line-height: 1.3; letter-spacing: -0.02em; white-space: nowrap; }}
      #wB {{ opacity: 0; }}
      #strike {{ position: absolute; left: 50%; top: 70px; width: {strike_w(A)*0.98:.0f}px; margin-left: -{strike_w(A)*0.49:.0f}px; height: 6px; background: var(--acc); transform-origin: 0 50%; }}
      .card {{ top: 520px; width: 400px; height: 172px; margin-left: -200px; padding: 24px 28px; opacity: 0; }}
      .card .lab {{ font-size: 28px; color: var(--mute); }}
      .card .num {{ position: absolute; left: 28px; bottom: 20px; font-size: 64px; line-height: 1; letter-spacing: -0.02em; }}
'''
mb = f'''        <div id="as">Mindbox · a team focused on</div>
        <div id="words" data-layout-allow-overlap="true">
          <div class="word" id="wA" data-layout-allow-overlap="true">{A}</div>
          <div class="word" id="wB" data-layout-allow-overlap="true">{B}</div>
          <div id="strike"></div>
        </div>
'''
labs = [("client churn","v1"),("points of CSAT","v2"),("UI/UX tickets","v3")]
for i,(lab,v) in enumerate(labs):
    mb += f'        <div class="card" id="c{i}" style="left: {800+(i-1)*436}px"><div class="lab">{lab}</div><div class="num" id="{v}">0</div></div>\n'
mj = '''
      const counter = (id, to, fmt, at) => {
        const o = { v: 0 };
        const el = document.getElementById(id);
        tl.set(o, { v: 0, onComplete: () => (el.textContent = fmt(0)) }, 0);
        tl.to(o, { v: to, duration: 0.9, ease: "power3.out", onUpdate: () => (el.textContent = fmt(Math.round(o.v))) }, at);
      };
      tl.set("#strike", { scaleX: 0 }, 0);
      tl.set(".card", { opacity: 0, y: 24 }, 0);

      tl.fromTo("#strike", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power3.inOut" }, 0.5);
      tl.to(["#wA", "#strike"], { yPercent: 40, opacity: 0, duration: 0.4, ease: "power2.in" }, 1.2);
      tl.fromTo("#wB", { yPercent: -40, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.6, ease: "expo.out" }, 1.45);

      tl.to(".card", { opacity: 1, y: 0, duration: 0.5, ease: "power3.out", stagger: 0.1 }, 1.9);
      [["v1", 8, (n) => `−${n}%`], ["v2", 12, (n) => `+${n}`], ["v3", 20, (n) => `−${n}%`]].forEach(([id, to, fmt], i) => {
        const t = 2.7 + i * 1.0;
        tl.to(`#c${i}`, { borderColor: "#f97029", duration: 0.2 }, t);
        counter(id, to, fmt, t);
        tl.fromTo(`#c${i}`, { y: 0 }, { y: -10, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, t);
        if (i < 2) tl.to(`#c${i}`, { borderColor: "#dcdcd8", duration: 0.3 }, t + 0.9);
      });

      tl.to(["#wB", ".card"], { opacity: 0, duration: 0.4, ease: "power2.in" }, 7.3);
      tl.set("#strike", { scaleX: 0 }, 7.7);
      tl.set(".card", { borderColor: "#dcdcd8" }, 7.7);
      tl.to(["#wA", "#strike"], { yPercent: 0, opacity: 1, duration: 0.3, ease: "power2.out" }, 7.7);
'''
mb_css += '''
      :root {{ --bg: #dff0e2; }} #stage {{ transform: scale(1.1); transform-origin: 50% 48%; }}'''.replace('{{','{').replace('}}','}')
open('/tmp/cov/mindbox/index.html','w').write(page('Mindbox — cover loop', mb_css, mb, mj))

# ---------- autodraw ----------
VW, VH = 820, 461
X0 = (1600 - (VW + 40 + 360)) // 2
ad_css = f'''
      #root {{ background: var(--bg); }} #stage {{ background: transparent; }}
      #as {{ top: 80px; }}
      #title {{ position: absolute; left: 0; right: 0; top: 150px; text-align: center; font-size: 104px; line-height: 1.3; letter-spacing: -0.02em; }}
      #vcard {{ left: {X0}px; top: 340px; width: {VW}px; height: {VH}px; background: transparent; }}
      #demo {{ position: absolute; left: {X0+2}px; top: 342px; width: {VW-4}px; height: {VH-4}px; object-fit: cover; border-radius: 18px; }}
      #money {{ left: {X0+VW+40}px; top: 340px; width: 360px; height: 200px; padding: 24px 28px; opacity: 0; border-color: var(--acc); }}
      #money .lab {{ font-size: 28px; color: var(--mute); }}
      #money .num {{ position: absolute; left: 28px; bottom: 22px; font-size: 64px; line-height: 1; letter-spacing: -0.02em; }}
      #note {{ left: {X0+VW+40}px; top: 564px; width: 360px; height: 200px; padding: 24px 28px; opacity: 0; }}
      #note .lab {{ font-size: 28px; color: var(--mute); line-height: 1.5; }}
      #note .t {{ position: absolute; left: 28px; bottom: 22px; font-size: 30px; line-height: 1.25; }}
'''
ad_root = '      <video id="demo" class="clip" data-start="0" data-duration="8" data-track-index="1" src="assets/autodraw-demo.mp4" muted playsinline></video>\n'
ab = '''        <div id="as">AI shape recognition</div>
        <div id="title">Autodraw</div>
        <div class="card" id="vcard"></div>
        <div class="card" id="money"><div class="lab">projected revenue</div><div class="num">~$700K</div></div>
'''
aj = '''
      tl.set(["#money"], { opacity: 0, y: 24 }, 0);
      tl.fromTo("#demo", { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power1.out" }, 0);
      tl.to("#money", { opacity: 1, y: 0, duration: 0.55, ease: "expo.out" }, 5.1);
      tl.fromTo("#money", { scale: 1 }, { scale: 1.04, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, 5.3);
      tl.to(["#demo", "#money"], { opacity: 0, duration: 0.4, ease: "power1.in" }, 7.6);
'''
ad_css += '''
      :root {{ --bg: #f6e3e8; }}'''.replace('{{','{').replace('}}','}')
open('/tmp/cov/autodraw/index.html','w').write(page('Autodraw — cover loop', ad_css, ab, aj, ad_root))
