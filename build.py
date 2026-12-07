# -*- coding: utf-8 -*-
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_a import ENTRIES
import data_b  # noqa: registers more entries into data_a.ENTRIES

ERAS = [
 ("antiquity", "Antiquity", "c. 3000 BCE – 1000 CE", "Counting made physical"),
 ("earlymodern", "Early Modern", "1600s – 1700s", "Arithmetic becomes machinery"),
 ("industrial", "Industrial Age", "1800s", "Programmable machines"),
 ("theory", "Theoretical Foundations", "1930s", "What is computable?"),
 ("firstelectronic", "First Electronic Computers", "1940s – 1950s", "From valves to stored programs"),
 ("mainframe", "Languages, Mainframes & Networks", "1950s – 1970s", "Software and interconnection"),
 ("micro", "Microprocessors, PCs & the Internet", "1970s – Today", "Computing for everyone"),
]

TIMELINE = [
 ("c. 3000 BCE", "Abacus", "Unknown (Mesopotamia, China, India)", "First calculating aid; positional arithmetic made physical."),
 ("c. 150 BCE", "Antikythera Mechanism", "Greek craftsmen", "Earliest known analogue computer; predicted eclipses with bronze gears."),
 ("c. 820", "Algebra & Hindu–Arabic numerals", "Al-Khwarizmi", "Systematic procedures and decimal place value — the root of the algorithm."),
 ("1617", "Napier's Bones", "John Napier", "Rods that mechanise multiplication; precursor to the slide rule."),
 ("1622", "Slide Rule", "William Oughtred", "Logarithmic scales; the engineer's calculator for 350 years."),
 ("1642", "Pascaline", "Blaise Pascal", "First mass-produced mechanical calculator with automatic carry."),
 ("1673", "Stepped Reckoner", "Gottfried Wilhelm Leibniz", "First machine to do all four arithmetic operations."),
 ("1703", "Binary Numeral System", "Gottfried Wilhelm Leibniz", "Two-symbol arithmetic — the representational basis of all digital systems."),
 ("1804", "Jacquard Loom", "Joseph Marie Jacquard", "Punched cards separate program from machine."),
 ("1822", "Difference Engine", "Charles Babbage", "First design for automatic, error-free computation."),
 ("1837", "Analytical Engine", "Charles Babbage", "First general-purpose programmable computer design: mill, store, branching."),
 ("1843", "Lovelace's Notes / first program", "Ada Lovelace", "First published algorithm; computer as symbol manipulator."),
 ("1847", "Boolean Algebra", "George Boole", "Logic reduced to algebra — later the basis of digital circuits."),
 ("1890", "Hollerith Tabulating Machine", "Herman Hollerith", "First large-scale data processing; origin of IBM."),
 ("1936", "Turing Machine", "Alan Turing", "Defined computability and the universal machine."),
 ("1937", "Switching Circuit Theory", "Claude Shannon", "Boolean algebra applied to relay circuits — digital design is born."),
 ("1941", "Z3", "Konrad Zuse", "First working programmable digital computer; binary floating point."),
 ("1942", "Atanasoff–Berry Computer", "Atanasoff & Berry", "First electronic digital computer; binary, valve-based."),
 ("1943", "Colossus", "Tommy Flowers / Bletchley Park", "First large-scale electronic digital computer; broke Lorenz cipher."),
 ("1944", "Harvard Mark I", "Howard Aiken / IBM", "First large automatic digital computer in the US."),
 ("1945", "ENIAC", "Eckert & Mauchly", "First general-purpose electronic computer; 17,468 valves."),
 ("1945", "Stored-Program Architecture", "John von Neumann", "Instructions and data in one memory — the blueprint of all modern computers."),
 ("1947", "Transistor", "Bardeen, Brattain & Shockley", "Solid-state switching; the most important invention in computing."),
 ("1948", "Manchester Baby", "Williams, Kilburn & Tootill", "First program run from electronic memory."),
 ("1949", "EDSAC", "Maurice Wilkes", "First practical stored-program computer; first subroutine library."),
 ("1951", "UNIVAC I", "Eckert & Mauchly", "First commercial computer in the US; computing enters business."),
 ("1952", "First Compiler (A-0)", "Grace Hopper", "Automatic translation from notation to machine code."),
 ("1953", "Magnetic Core Memory", "Jay Forrester / MIT", "First practical random-access memory; standard for two decades."),
 ("1957", "FORTRAN", "John Backus / IBM", "First widely used high-level language; compilers proven viable."),
 ("1958", "Integrated Circuit", "Jack Kilby; Robert Noyce", "Many components on one chip — modern electronics begins."),
 ("1959", "COBOL", "CODASYL / Grace Hopper", "First industry-standard business language."),
 ("1960", "LISP", "John McCarthy", "Symbolic computing, recursion and garbage collection."),
 ("1963", "ASCII", "ASA X3.2 / Robert Bemer", "Standard character encoding for interoperable text."),
 ("1964", "IBM System/360", "IBM (Amdahl, Brooks, Evans)", "First unified computer family; the 8-bit byte standardised."),
 ("1964", "Computer Mouse & GUI", "Douglas Engelbart", "Pointing device and the interactive computing paradigm."),
 ("1969", "ARPANET", "ARPA / Roberts, Kleinrock", "First packet-switched network — the ancestor of the Internet."),
 ("1969", "UNIX", "Thompson & Ritchie", "Portable, multi-user OS; the ancestor of Linux, macOS, Android."),
 ("1970", "Relational Database Model", "Edgar F. Codd", "Tables and declarative queries; foundation of the database industry."),
 ("1971", "Intel 4004", "Faggin, Hoff, Mazor, Shima", "First commercial microprocessor — a CPU on a chip."),
 ("1972", "C Language", "Dennis Ritchie", "Portable systems programming; ancestor of most modern syntax."),
 ("1973", "Xerox Alto", "Xerox PARC", "First GUI workstation with mouse, Ethernet and WYSIWYG."),
 ("1973", "Ethernet", "Robert Metcalfe & David Boggs", "The dominant local-area networking standard."),
 ("1974", "TCP/IP", "Vint Cerf & Bob Kahn", "The protocol suite of the Internet."),
 ("1974", "SQL", "Chamberlin & Boyce / IBM", "The standard language of relational data."),
 ("1975", "Altair 8800", "Ed Roberts / MITS", "The kit computer that sparked the PC revolution."),
 ("1977", "Apple II", "Wozniak & Jobs", "First mass-market personal computer."),
 ("1979", "VisiCalc", "Bricklin & Frankston", "The first killer app; the electronic spreadsheet."),
 ("1981", "IBM PC", "IBM / Microsoft", "Established the PC standard and the open-clone market."),
 ("1983", "Domain Name System", "Paul Mockapetris", "Human-readable names for Internet addresses."),
 ("1984", "Macintosh", "Apple", "The GUI reaches a mass audience."),
 ("1984", "Flash Memory", "Fujio Masuoka / Toshiba", "Non-volatile solid-state storage for portable devices."),
 ("1985", "ARM Architecture", "Wilson & Furber / Acorn", "Low-power RISC design; now the most widely deployed ISA."),
 ("1989", "World Wide Web", "Tim Berners-Lee / CERN", "Hypertext over the Internet — the Web is born."),
 ("1991", "Linux", "Linus Torvalds", "Open-source kernel; now the backbone of servers and Android."),
 ("1991", "Python", "Guido van Rossum", "Readable general-purpose language; later the language of data and AI."),
 ("1993", "Mosaic", "Andreessen & Bina / NCSA", "The browser that popularised the Web."),
 ("1994", "Bluetooth", "Ericsson", "Short-range wireless for personal devices."),
 ("1995", "Java", "James Gosling / Sun", "Write once, run anywhere — the virtual machine model."),
 ("1996", "USB", "USB Implementers Forum", "One universal port for peripherals."),
 ("1997", "Deep Blue", "IBM", "First computer to beat a reigning world chess champion in a match."),
 ("1997", "Wi-Fi (802.11)", "IEEE 802.11 working group", "Wireless local networking at Ethernet-like speeds."),
 ("1998", "Google Search / PageRank", "Page & Brin", "Link-based ranking makes the web navigable."),
 ("2001", "Wikipedia", "Wales & Sanger", "Mass collaborative knowledge production."),
 ("2005", "Git", "Linus Torvalds", "Distributed version control; the backbone of modern development."),
 ("2006", "AWS / Cloud Computing", "Amazon", "On-demand utility computing; near-zero barrier to launch."),
 ("2006", "CUDA", "NVIDIA", "General-purpose GPU computing — the platform for deep learning."),
 ("2007", "iPhone", "Apple", "The modern smartphone and the app economy."),
 ("2008", "Bitcoin / Blockchain", "Satoshi Nakamoto", "Decentralised, tamper-evident digital value transfer."),
 ("2012", "AlexNet", "Krizhevsky, Sutskever & Hinton", "Deep learning becomes the dominant AI paradigm."),
 ("2012", "Raspberry Pi", "Raspberry Pi Foundation", "Low-cost computing for education and physical computing."),
 ("2013", "Docker / Containers", "Solomon Hykes", "Portable, reproducible application packaging."),
 ("2014", "Kubernetes", "Google / CNCF", "Container orchestration — the operating system of the cloud."),
 ("2017", "Transformer", "Vaswani et al. / Google", "Attention-based architecture behind modern AI."),
 ("2019", "Quantum Supremacy (Sycamore)", "Google Quantum AI", "Quantum hardware outperforms classical on a sampling task."),
 ("2022", "ChatGPT / Large Language Models", "OpenAI", "Generative AI reaches mass adoption; conversation as interface."),
]

def esc(s):
    return s

def entry_html(e, idx):
    refs = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in e["refs"]
    )
    return f'''
<article class="entry" id="e{idx}">
  <div class="entry-media">
    <img src="images/{e['img']}" alt="{html.escape(e['name'])}" loading="lazy">
    <span class="entry-num">{idx:02d}</span>
  </div>
  <div class="entry-body">
    <div class="entry-head">
      <h3>{e['name']}</h3>
      <span class="year">{html.escape(e['year'])}</span>
    </div>
    <dl class="meta">
      <div><dt>Inventor / key contributor</dt><dd>{e['people']}</dd></div>
      <div><dt>Date &amp; basis</dt><dd>{e['yearnote']}</dd></div>
    </dl>
    <div class="fields">
      <div class="field"><h4>Historical background</h4><p>{e['background']}</p></div>
      <div class="field"><h4>Purpose &amp; primary functions</h4><p>{e['purpose']}</p></div>
      <div class="field"><h4>Important features</h4><p>{e['features']}</p></div>
      <div class="field"><h4>Contribution to computing &amp; IT</h4><p>{e['contribution']}</p></div>
      <div class="field"><h4>Influence &amp; modern applications</h4><p>{e['modern']}</p></div>
    </div>
    <div class="refs"><h4>References</h4><ul>{refs}</ul></div>
  </div>
</article>'''

def build():
    by_era = {}
    for e in ENTRIES:
        by_era.setdefault(e["era"], []).append(e)

    nav = "".join(
        f'<a href="#{k}"><span class="nav-era">{html.escape(t)}</span><span class="nav-sub">{html.escape(s)}</span></a>'
        for k, t, s, _ in ERAS
    )

    sections = []
    n = 0
    for key, title, span, tagline in ERAS:
        items = by_era.get(key, [])
        if not items:
            continue
        cards = []
        for e in items:
            n += 1
            cards.append(entry_html(e, n))
        sections.append(f'''
<section class="era" id="{key}">
  <header class="era-head">
    <div class="era-kicker">{html.escape(span)}</div>
    <h2>{html.escape(title)}</h2>
    <p class="era-tag">{html.escape(tagline)}</p>
    <div class="era-count">{len(items)} entr{'y' if len(items)==1 else 'ies'}</div>
  </header>
  <div class="entries">{''.join(cards)}</div>
</section>''')

    tl = "".join(f'''
  <li class="tl-item">
    <div class="tl-year">{html.escape(y)}</div>
    <div class="tl-dot"></div>
    <div class="tl-body">
      <h4>{html.escape(nm)}</h4>
      <div class="tl-who">{html.escape(who)}</div>
      <p>{html.escape(desc)}</p>
    </div>
  </li>''' for y, nm, who, desc in TIMELINE)

    # references: unique
    seen = {}
    for e in ENTRIES:
        for t, u in e["refs"]:
            seen.setdefault(u, t)
    reflist = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a><span class="ref-url">{html.escape(u)}</span></li>'
        for u, t in sorted(seen.items(), key=lambda x: x[1].lower())
    )

    total = len(ENTRIES)
    years = len(TIMELINE)

    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The History of Computing &amp; Information Technology — A Research Study</title>
<meta name="description" content="A comprehensive research study of the major inventions, discoveries and innovations in the history of computing and information technology, from the abacus to large language models.">
<style>
:root{{
  --ink:#12161c; --ink-2:#2b333d; --muted:#5d6875; --line:#dfe3e8;
  --paper:#fbfaf7; --paper-2:#f3f1ec; --card:#ffffff;
  --accent:#b4531a; --accent-2:#0f4c5c; --gold:#c99a2e;
}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{
  margin:0; background:var(--paper); color:var(--ink);
  font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  font-size:17px; line-height:1.65; -webkit-font-smoothing:antialiased;
}}
h1,h2,h3,h4,.sans{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}}
a{{color:var(--accent-2);text-decoration:none;border-bottom:1px solid rgba(15,76,92,.25)}}
a:hover{{color:var(--accent);border-bottom-color:var(--accent)}}
img{{max-width:100%;display:block}}

/* ---------- hero ---------- */
.hero{{
  position:relative; background:var(--ink); color:#f4f1ea; overflow:hidden;
  padding:clamp(48px,8vw,110px) 24px clamp(40px,6vw,80px);
}}
.hero::before{{
  content:""; position:absolute; inset:0;
  background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);
  background-size:44px 44px; opacity:.7;
}}
.hero-inner{{position:relative;max-width:1120px;margin:0 auto}}
.eyebrow{{
  font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:12px; letter-spacing:.22em;
  text-transform:uppercase; color:var(--gold); margin:0 0 22px;
}}
.hero h1{{
  font-size:clamp(34px,6vw,68px); line-height:1.04; letter-spacing:-.02em;
  margin:0 0 22px; font-weight:700; max-width:16ch;
}}
.hero h1 em{{font-style:normal;color:var(--gold)}}
.hero p.lede{{
  font-size:clamp(16px,2vw,20px); max-width:62ch; color:#c9c4b8; margin:0 0 40px;
}}
.stats{{display:flex;flex-wrap:wrap;gap:14px}}
.stat{{
  border:1px solid rgba(255,255,255,.18); border-radius:2px; padding:14px 20px; min-width:130px;
  background:rgba(255,255,255,.03);
}}
.stat b{{display:block;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:26px;color:#fff;line-height:1.1}}
.stat span{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#9aa3ad}}

/* ---------- nav ---------- */
.nav{{position:sticky;top:0;z-index:50;background:rgba(251,250,247,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
.nav-inner{{max-width:1120px;margin:0 auto;display:flex;gap:4px;overflow-x:auto;padding:0 16px;scrollbar-width:thin}}
.nav a{{
  flex:0 0 auto; padding:14px 14px 12px; border-bottom:2px solid transparent; color:var(--muted);
  display:flex; flex-direction:column; gap:2px; border-radius:0;
}}
.nav a:hover{{color:var(--ink);border-bottom-color:var(--accent);background:var(--paper-2)}}
.nav-era{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:12.5px;font-weight:600;letter-spacing:.02em;white-space:nowrap}}
.nav-sub{{font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;opacity:.7;white-space:nowrap}}

/* ---------- layout ---------- */
.wrap{{max-width:1120px;margin:0 auto;padding:0 24px}}
.intro{{padding:clamp(40px,6vw,72px) 0 8px}}
.intro-grid{{display:grid;grid-template-columns:1.4fr 1fr;gap:clamp(24px,4vw,56px);align-items:start}}
.intro h2{{font-size:clamp(24px,3vw,34px);margin:0 0 18px;letter-spacing:-.01em}}
.intro p{{color:var(--ink-2);margin:0 0 16px}}
.pull{{
  border-left:3px solid var(--accent); padding:6px 0 6px 20px; margin:0;
  font-size:19px; font-style:italic; color:var(--ink-2);
}}
.note{{
  background:var(--paper-2); border:1px solid var(--line); padding:20px 22px; border-radius:2px;
  font-size:14.5px; color:var(--muted); line-height:1.6;
}}
.note h4{{margin:0 0 8px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink)}}

/* ---------- timeline ---------- */
.timeline-sec{{padding:clamp(48px,7vw,90px) 0;background:var(--paper-2);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:clamp(40px,6vw,70px)}}
.sec-head{{max-width:1120px;margin:0 auto 40px;padding:0 24px}}
.sec-head .kicker{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin:0 0 10px}}
.sec-head h2{{font-size:clamp(26px,3.6vw,40px);margin:0 0 12px;letter-spacing:-.015em}}
.sec-head p{{color:var(--muted);max-width:70ch;margin:0}}
.tl{{list-style:none;margin:0 auto;padding:0 24px;max-width:900px;position:relative}}
.tl::before{{content:"";position:absolute;left:calc(24px + 96px);top:8px;bottom:8px;width:1px;background:var(--line)}}
.tl-item{{display:grid;grid-template-columns:96px 1px 1fr;gap:0 26px;padding:0 0 26px;position:relative}}
.tl-year{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:13px;font-weight:700;color:var(--accent);text-align:right;padding-top:2px;letter-spacing:.01em}}
.tl-dot{{position:relative}}
.tl-dot::before{{content:"";position:absolute;left:-4px;top:8px;width:9px;height:9px;border-radius:50%;background:var(--paper-2);border:2px solid var(--accent)}}
.tl-body h4{{margin:0 0 2px;font-size:16.5px;letter-spacing:-.005em}}
.tl-who{{font-size:12.5px;color:var(--accent-2);font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;margin-bottom:4px}}
.tl-body p{{margin:0;font-size:14.5px;color:var(--muted);line-height:1.55}}

/* ---------- eras ---------- */
.era{{padding:clamp(48px,7vw,88px) 0 0}}
.era-head{{max-width:1120px;margin:0 auto 34px;padding:0 24px;position:relative}}
.era-kicker{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:8px}}
.era-head h2{{font-size:clamp(26px,3.6vw,40px);margin:0 0 6px;letter-spacing:-.015em}}
.era-tag{{margin:0;color:var(--muted);font-style:italic}}
.era-count{{position:absolute;right:24px;top:6px;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line);padding:5px 10px;border-radius:2px}}

.entries{{max-width:1120px;margin:0 auto;padding:0 24px;display:flex;flex-direction:column;gap:26px}}
.entry{{
  display:grid;grid-template-columns:300px 1fr;gap:0;background:var(--card);
  border:1px solid var(--line);border-radius:3px;overflow:hidden;
  box-shadow:0 1px 2px rgba(18,22,28,.04);
}}
.entry-media{{position:relative;background:var(--paper-2);border-right:1px solid var(--line);min-height:220px}}
.entry-media img{{width:100%;height:100%;object-fit:cover;position:absolute;inset:0}}
.entry-num{{
  position:absolute;left:12px;top:12px;background:rgba(18,22,28,.82);color:#fff;
  font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:.1em;
  padding:4px 8px;border-radius:2px;
}}
.entry-body{{padding:26px 30px 24px}}
.entry-head{{display:flex;flex-wrap:wrap;align-items:baseline;gap:10px 16px;margin-bottom:14px;padding-bottom:14px;border-bottom:1px solid var(--line)}}
.entry-head h3{{margin:0;font-size:clamp(19px,2.2vw,25px);letter-spacing:-.015em;line-height:1.2}}
.year{{
  font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:12px;font-weight:700;
  color:#fff;background:var(--accent-2);padding:4px 9px;border-radius:2px;white-space:nowrap;
}}
.meta{{display:grid;grid-template-columns:1fr 1fr;gap:14px 24px;margin:0 0 20px}}
.meta dt{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);margin-bottom:3px}}
.meta dd{{margin:0;font-size:14.5px;color:var(--ink-2);line-height:1.5}}
.fields{{display:grid;gap:14px}}
.field h4{{margin:0 0 3px;font-size:11px;letter-spacing:.13em;text-transform:uppercase;color:var(--accent)}}
.field p{{margin:0;font-size:15px;color:var(--ink-2);line-height:1.62}}
.refs{{margin-top:18px;padding-top:14px;border-top:1px dashed var(--line)}}
.refs h4{{margin:0 0 6px;font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted)}}
.refs ul{{margin:0;padding-left:18px}}
.refs li{{font-size:13px;color:var(--muted);margin-bottom:3px}}

/* ---------- references ---------- */
.refsec{{padding:clamp(48px,7vw,90px) 0;margin-top:clamp(48px,7vw,80px);background:var(--ink);color:#d8d3c8}}
.refsec .sec-head h2{{color:#fff}}
.refsec .sec-head p{{color:#9aa3ad}}
.refsec .kicker{{color:var(--gold)}}
.reflist{{max-width:1120px;margin:0 auto;padding:0 24px;columns:2;column-gap:44px;list-style:none}}
.reflist li{{break-inside:avoid;margin:0 0 16px;font-size:13.5px;line-height:1.5}}
.reflist a{{color:#e8e3d8;border-bottom-color:rgba(232,227,216,.3)}}
.reflist a:hover{{color:var(--gold);border-bottom-color:var(--gold)}}
.ref-url{{display:block;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:10.5px;color:#6f7883;word-break:break-all;margin-top:2px}}

footer{{background:#0b0e12;color:#6f7883;padding:34px 24px;font-size:12.5px;text-align:center}}
footer .wrap{{max-width:1120px}}

@media (max-width:900px){{
  .intro-grid{{grid-template-columns:1fr}}
  .entry{{grid-template-columns:1fr}}
  .entry-media{{min-height:200px;border-right:none;border-bottom:1px solid var(--line)}}
  .entry-media img{{position:relative;height:220px}}
  .reflist{{columns:1}}
  .meta{{grid-template-columns:1fr}}
  .tl::before{{left:calc(24px + 62px)}}
  .tl-item{{grid-template-columns:62px 1px 1fr;gap:0 18px}}
  .tl-year{{font-size:11.5px}}
  .era-count{{position:static;display:inline-block;margin-top:10px}}
}}
@media (max-width:520px){{
  body{{font-size:16px}}
  .entry-body{{padding:20px 18px}}
  .hero{{padding-left:18px;padding-right:18px}}
  .wrap,.entries,.sec-head,.era-head,.tl,.reflist{{padding-left:18px;padding-right:18px}}
}}
</style>
</head>
<body>

<header class="hero">
  <div class="hero-inner">
    <p class="eyebrow">Research Study · History of Computing &amp; IT</p>
    <h1>From the abacus to the <em>algorithm</em></h1>
    <p class="lede">A comprehensive study of the inventions, discoveries and innovations that built computing and information technology — the people behind them, the circumstances that produced them, and how each one made the next possible.</p>
    <div class="stats">
      <div class="stat"><b>{total}</b><span>Research entries</span></div>
      <div class="stat"><b>{years}</b><span>Timeline milestones</span></div>
      <div class="stat"><b>7</b><span>Historical eras</span></div>
      <div class="stat"><b>5,000+</b><span>Years covered</span></div>
    </div>
  </div>
</header>

<nav class="nav"><div class="nav-inner">{nav}</div></nav>

<main>
<div class="wrap intro">
  <div class="intro-grid">
    <div>
      <h2>How this study is organised</h2>
      <p>Computing did not begin with the electronic computer. It began with the need to count, and it advanced through a long chain of ideas: positional notation, mechanical gearing, punched-card programming, symbolic logic, electronic switching, stored programs, and finally the miniaturisation of entire processors onto silicon.</p>
      <p>This document traces that chain across seven eras. Each entry records the invention, the people responsible, the date and the basis of that date (invention, patent, demonstration or release), the historical circumstances, its purpose and features, its contribution to the field, and its influence on the technology we use today. Every entry is illustrated and referenced.</p>
      <p>Read in sequence, the entries show a clear pattern: <strong>each era solved the bottleneck of the one before it.</strong> Mechanical calculators were limited by gearing; electronics removed that limit but created a programming bottleneck; high-level languages and compilers removed that; the integrated circuit removed the cost and reliability limits of discrete components; and networking removed the limits of the single machine.</p>
    </div>
    <aside>
      <blockquote class="pull">"The Analytical Engine weaves algebraical patterns just as the Jacquard loom weaves flowers and leaves."<br><span style="font-size:14px;font-style:normal;color:var(--muted)">— Ada Lovelace, 1843</span></blockquote>
      <div class="note" style="margin-top:24px">
        <h4>Note on dates</h4>
        <p style="margin:0">Where sources differ, this study distinguishes between the <em>conception</em> of an idea, its <em>patent</em>, its first working <em>demonstration</em>, and its <em>public or commercial release</em>. The year shown on each entry is the most commonly cited milestone; the "Date &amp; basis" field gives the precise qualification.</p>
      </div>
    </aside>
  </div>
</div>

<section class="timeline-sec" id="timeline">
  <div class="sec-head">
    <p class="kicker">Chronology</p>
    <h2>Historical timeline of computing &amp; IT</h2>
    <p>{years} milestones in chronological order, from the first calculating boards to large language models. Each entry names the breakthrough, its key contributor and why it mattered.</p>
  </div>
  <ol class="tl">{tl}
  </ol>
</section>

{''.join(sections)}

<section class="refsec" id="references">
  <div class="sec-head">
    <p class="kicker">Sources</p>
    <h2>References &amp; further reading</h2>
    <p>All entries draw on the following sources. Image credits: photographs and diagrams are sourced from Wikimedia Commons via the Wikipedia article for each subject, and are used here for educational purposes under their respective free licences (CC BY-SA, CC BY, or public domain).</p>
  </div>
  <ul class="reflist">{reflist}</ul>
</section>
</main>

<footer>
  <div class="wrap">
    <p style="margin:0 0 6px">The History of Computing &amp; Information Technology — a research study.</p>
    <p style="margin:0">Compiled from public reference sources. Images via Wikimedia Commons. Prepared for educational use.</p>
  </div>
</footer>

</body>
</html>'''

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print("entries:", total, "timeline:", years, "refs:", len(seen))

if __name__ == "__main__":
    build()
