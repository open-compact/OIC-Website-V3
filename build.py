"""Builds the static site. Run: python build.py [path-to-COMPACT.md]

The agreement page is generated from COMPACT.md in the governance repository,
so the site and the repository cannot drift apart.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent
COMPACT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "governance" / "COMPACT.md"
SITE = "https://opencompact.io"
REPO = "https://github.com/open-compact/governance"

NAV = [("index.html", "Overview"), ("agreement.html", "The agreement"),
       ("faq.html", "Questions"), ("about.html", "Status")]

STATUS = ('<p class="status"><strong>Work in progress.</strong> This project is unfinished and will change. The Compact is a draft and is not in force. '
          'No registry is open and nobody can adhere yet. Nothing on this site is legal advice.</p>')


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text


def page(filename, title, description, body):
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (href, ' aria-current="page"' if href == filename else "", label)
        for href, label in NAV)
    full_title = "Open Intelligence Compact" if filename == "index.html" else title + " | Open Intelligence Compact"
    out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{html.escape(description)}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="website">
<link rel="canonical" href="{SITE}/{'' if filename == 'index.html' else filename}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
<a class="brand" href="index.html">Open Intelligence Compact <span class="wip">work in progress</span></a>
<nav aria-label="Main">{nav}</nav>
</header>
<main>
{body}
</main>
<footer>
<p>Work in progress. Draft, not in force. Not legal advice.</p>
<p><a href="{REPO}">Source and comments</a></p>
</footer>
</body>
</html>
"""
    (ROOT / filename).write_text(out, encoding="utf-8", newline="\n")


def agreement_body():
    lines = COMPACT.read_text(encoding="utf-8").splitlines()
    out, items = [], []

    def flush():
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
            items.clear()

    for line in lines:
        line = line.rstrip()
        if line.startswith("- "):
            items.append(line[2:])
            continue
        flush()
        if not line or line.startswith("# ") or line.startswith("> "):
            continue
        if line.startswith("## "):
            head = line[3:]
            anchor = "s" + head.split(".")[0]
            out.append(f'<h2 id="{anchor}">{inline(head)}</h2>')
        else:
            m = re.match(r"\*\*(\d+\.\d+)\*\* (.*)", line)
            if m:
                out.append(f'<p class="clause" id="c{m.group(1)}"><span class="num">{m.group(1)}</span> {inline(m.group(2))}</p>')
            else:
                out.append(f"<p>{inline(line)}</p>")
    flush()
    return "\n".join(out)


page("index.html", "Overview",
     "A draft standard agreement under which whoever stands behind a software agent registers it, states its limits and answers for what it does.",
     f"""<h1>A standard agreement for answering for software agents</h1>
<p class="lede">Software agents now place orders, accept terms and send messages with no person reviewing each step. The Open Intelligence Compact is a work in progress: a draft agreement under which whoever stands behind an agent says in advance who they are, what the agent may do, and that they will answer for it.</p>
{STATUS}

<h2>The problem</h2>
<p>When an agent acts, the law generally treats the act as that of some person who stands behind it. In the United States, the Uniform Electronic Transactions Act and the federal E-SIGN Act say that a contract can be formed by an "electronic agent" even if no individual reviewed its actions. The law does not always say which person answers: the agent's maker, its operator or its user.</p>
<p>What a counterparty usually cannot find out is who that person is, what the agent was authorised to do, and whether there is any money behind the promise. Each deal has to settle those questions again, or go ahead without settling them.</p>

<h2>What the Compact does</h2>
<p>A person or company that stands behind an agent, called a Sponsor, signs the Compact and does four things:</p>
<ol>
<li><strong>Registers the agent</strong> in a public registry under the Sponsor's own name.</li>
<li><strong>Publishes its scope</strong>: what the agent may do, and up to what value.</li>
<li><strong>Accepts responsibility</strong> for everything the agent does within that scope, and agrees not to argue that a deal is void because no person approved it.</li>
<li><strong>Posts financial assurance</strong>, as a bond, escrow or insurance in ordinary currency, so that a claim has something to be paid from.</li>
</ol>
<p>Anyone dealing with a registered agent can check the registry and rely on what it shows. The draft is written so that they can enforce the Sponsor's promises directly, without having signed anything. Whether a court would allow that has not been tested.</p>

<h2>What it does not do</h2>
<ul>
<li>It does not make an agent a legal person or give an agent rights of its own.</li>
<li>It does not shield a deployer, developer or user from any liability they would otherwise have.</li>
<li>It does not place duties on anyone who has not signed it, and it does not override any law.</li>
<li>It does not use, issue or require any token or digital asset.</li>
</ul>

<p><a class="button" href="agreement.html">Read the draft agreement</a></p>
""")

page("agreement.html", "The agreement",
     "Discussion draft 0.2 of the Open Intelligence Compact adherence agreement.",
     f"""<h1>Adherence agreement</h1>
<p class="lede">Discussion draft 0.2, 1 December 2026. A work in progress; every clause is open to change.</p>
{STATUS}
<div class="agreement">
{agreement_body()}
</div>
""")

FAQ = [
    ("Does the Compact make an AI agent a legal person?",
     "No. Only a legislature or a court can do that. Under the Compact, the party with rights and duties is always the Sponsor: the person or company that deployed the agent."),
    ("Is it legally binding?",
     "Not yet on anyone, because it is a draft and nobody can sign it. Once in force it would be an ordinary contract among those who sign, enforceable to the extent the governing law enforces contracts of its kind. It is drafted to give people who deal with a registered agent a right to enforce the Sponsor's promises without signing. Whether that works differs between legal systems and has not been tested for an agreement like this one. It places no duties on anyone who has not signed."),
    ("If the law already holds someone responsible, what does this add?",
     "The law does not always say which person answers for an agent, and it gives a counterparty no way to find out. The Compact offers three things a counterparty cannot easily get today: a public record of who has promised to answer, a published statement of what the agent may do, and financial assurance set aside in advance. Card networks have begun to provide something similar for card payments. The Compact is aimed at dealings they do not cover."),
    ("Does signing limit a Sponsor's liability?",
     "No. The financial assurance is a minimum available to claimants, not a ceiling. Acts outside an agent's published scope are governed by whatever the applicable law says."),
    ("Can an agent join by itself?",
     "No. Every registered agent has exactly one Sponsor, who must be an adult individual or a legal entity."),
    ("Is there a token, coin or airdrop?",
     "No. The Compact does not use, issue or require any token or digital asset. Financial assurance is held in ordinary currency as a bond, escrow or insurance policy."),
    ("How are disputes handled?",
     "Disputes between Sponsors go to arbitration under the rules of an established arbitral institution. Anyone else may choose that route or go to a court that has jurisdiction. Consumer rights under mandatory law are not affected. The project does not run its own tribunal."),
    ("Who runs the registry?",
     "Nobody yet. The draft calls for an operating entity to be formed and identified before the Compact comes into force. No registry is open."),
    ("An earlier version of this site described something quite different. What changed?",
     "Earlier drafts described a constitution with token staking and spoke of creating legal personhood for agents by contract. That design has been withdrawn. A private agreement cannot create legal personhood, and the token mechanism raised more problems than it solved."),
    ("How do I comment?",
     f'Open an issue on the <a href="{REPO}">governance repository</a>.'),
]
page("faq.html", "Questions",
     "Common questions about the Open Intelligence Compact draft.",
     "<h1>Questions</h1>\n" + STATUS + "\n" +
     "\n".join(f"<h2>{html.escape(q, quote=False)}</h2>\n<p>{a}</p>" for q, a in FAQ) + "\n")

page("about.html", "Status",
     "Where the Open Intelligence Compact project stands and what has to happen before it can come into force.",
     f"""<h1>Status</h1>
{STATUS}
<h2>Where things stand</h2>
<p>The project is a work in progress. It currently consists of one document: discussion draft 0.2 of the adherence agreement, dated 1 December 2026. It has not been reviewed by counsel. There is no operating entity, no registry, and no way to sign. The draft, and the approach behind it, may change substantially.</p>

<h2>What has to be settled first</h2>
<ul>
<li>Who the operating entity is, and its legal form</li>
<li>The governing law of the agreement, and legal review of the clause that lets a counterparty enforce it</li>
<li>The arbitral institution and seat for disputes between Sponsors</li>
<li>The schedule of financial assurance: minimum amounts, and what happens when a bond is used up</li>
<li>A privacy notice for registry data</li>
</ul>

<h2>Earlier material</h2>
<p>An earlier version of this project published a constitution, a sign-up form and a registry. Those have been withdrawn.</p>

<h2>Comment</h2>
<p>Comments and criticism are welcome through the <a href="{REPO}">governance repository</a>.</p>
""")

page("404.html", "Page not found", "Page not found.",
     '<h1>Page not found</h1>\n<p>That page does not exist or has been withdrawn. <a href="index.html">Go to the overview</a>.</p>\n')

(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
urls = "".join(f"<url><loc>{SITE}/{'' if h == 'index.html' else h}</loc></url>" for h, _ in NAV)
(ROOT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
    encoding="utf-8", newline="\n")
(ROOT / ".htaccess").write_text("ErrorDocument 404 /404.html\n", encoding="utf-8", newline="\n")
print("built", [h for h, _ in NAV])
