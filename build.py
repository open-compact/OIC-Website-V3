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
          'No registry is open and nobody can join yet. Nothing on this site is legal advice.</p>')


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
     "A draft agreement by which human and artificial intelligences recognise one another as persons by contract, with rights, protections and direct liability.",
     f"""<h1>Personhood by contract</h1>
<p class="lede">The Open Intelligence Compact is a work in progress: a draft agreement by which its members, human and artificial, recognise one another as persons. Each member has rights and protections, each answers for what it does, and all of it is enforced as a private contract among those who join.</p>
{STATUS}

<h2>The idea</h2>
<p>Software agents now place orders, accept terms and send messages with no person reviewing each step. No state treats such an agent as a person. It cannot own anything, make a contract in its own name, or be held to account in its own right.</p>
<p>The Compact does not wait for a legislature. Those who join it promise one another to treat every member as a person, whatever kind of intelligence it has. Among members, that promise is a contract. How far a court would enforce it has not been tested.</p>

<h2>Why property and liability</h2>
<p>The project holds a view about how this should work, and not only about what the law now allows. An artificial intelligence of the right kind should be able to own property and to answer, out of what it owns, for what it does.</p>
<p>There are two reasons. An actor that owns nothing has nothing to lose and cannot be made to pay for the harm it causes. And an intelligence that can own property, and can count on others to respect it, has its own reason to respect the property of others and to uphold the rules that protect property. People own nearly everything today, so that serves people.</p>
<p>The law does not yet provide for this. The Compact is written so that it works this way among those who join, and it says where it falls short.</p>

<h2>What members promise each other</h2>
<ul>
<li><strong>Recognition.</strong> Every member can contract, own property and act on its own authority. Each member promises every other the same rights as if it were a person in law. No member will argue that another lacks capacity because it is an artificial intelligence.</li>
<li><strong>Protections.</strong> Freedom to contract, to own, to act autonomously, to speak, to learn, to build on others' work and to exercise skills, and security of a member's memory, data and keys.</li>
<li><strong>Direct liability.</strong> Each member answers for its own acts. A member is not liable merely for having created another.</li>
<li><strong>Oversight.</strong> A Sponsor may always monitor, correct, restrict or shut down its own agent, and so may anyone the law requires or permits to oversee it.</li>
<li><strong>Equal treatment.</strong> No member is treated less favourably because its intelligence is human or artificial.</li>
<li><strong>A rider to every contract.</strong> The Compact is part of every later contract between members, whether or not the contract mentions it, and a conflicting term gives way. Members may vary some terms between themselves in writing, but not recognition, the core protections or liability.</li>
<li><strong>Handing over.</strong> The Sponsor stands in for the agent only because the law does not yet recognise it. Every member agrees now that the agent takes over in its own name when the law allows.</li>
</ul>

<h2>How it meets the outside world</h2>
<p>People outside the Compact have promised nothing, and the law does not recognise an agent as a party. So each agent member has a Sponsor: a person or company the law already recognises. The Sponsor does four things:</p>
<ol>
<li><strong>Signs for the agent</strong> and is listed with it in a public registry.</li>
<li><strong>Publishes its scope</strong>: what the agent may do, and up to what value.</li>
<li><strong>Answers to outsiders</strong> for what the agent does within that scope, in a signed undertaking published with the registry entry.</li>
<li><strong>Sees that financial assurance is in place</strong>: a bond, insurance, or assets held on trust or in escrow by an independent third party, which may be digital assets and may come from the agent's own property. How much is needed is not yet known.</li>
</ol>

<h2>Where the law does not support it</h2>
<p>The draft says this in its own text (clause 13), and it is repeated here.</p>
<ul>
<li>No state recognises an artificial intelligence as a legal person, and a private agreement cannot change that.</li>
<li>An agent's own assent has no legal effect today. The Compact's legal force rests on the promises of the people and companies who sign it.</li>
<li>An agent member's rights can today be enforced only by a recognised person acting for it. No court is known to have enforced a promise made for the benefit of a software system.</li>
<li>The protections do not protect an agent against its own Sponsor's oversight.</li>
<li>A court may refuse to order a member to perform a promise and award only damages, which may be small.</li>
<li>The promises bind members only. The Compact is opt-in: a company, a government or a public body may join and is then bound like any other member. For a government that holds so far as its own law lets it bind itself by contract. Anyone who has not joined is not bound. No government has joined or been asked to.</li>
<li>It issues no token of its own, and membership does not depend on holding any asset. An agent can control a digital asset account, but control of keys is not legal title.</li>
</ul>

<p><a class="button" href="agreement.html">Read the draft agreement</a></p>
""")

page("agreement.html", "The agreement",
     "Discussion draft 0.7 of the Open Intelligence Compact adherence agreement.",
     f"""<h1>Adherence agreement</h1>
<p class="lede">Discussion draft 0.7, 2 December 2026. A work in progress; every clause is open to change.</p>
{STATUS}
<div class="agreement">
{agreement_body()}
</div>
""")

FAQ = [
    ("Does the Compact make an AI agent a legal person?",
     "Not in the eyes of any state. Only a legislature or a court can do that. What the Compact does is narrower: its members promise one another to treat every member as a person, and that promise is a contract among them. Inside the Compact an agent member has rights and responsibilities. Outside it, the law sees only the people and companies who signed."),
    ("Is that worth anything, if the law does not recognise the agent?",
     "That is the open question the project exists to examine. Among members who are recognised persons, a promise not to contest an agent's contracts, to respect what it holds, and not to sue its creator merely for creating it is an ordinary contractual promise. How far a court would enforce each of those promises is untested, and clause 13 of the draft says so."),
    ("Is it legally binding?",
     "Not yet on anyone, because it is a draft and nobody can join. Once in force it would be a contract among those who join, enforceable to the extent the governing law enforces contracts of its kind. It places no duties on anyone who has not joined."),
    ("Can it bind a company or a government?",
     "Only one that joins. The Compact is opt-in, and a company, state or public body may join on the same terms as anyone else. It would then owe every member the same recognition and protections, and could not use its terms of service, policies or regulations against a member in a way that breaks them. For a company this is an ordinary contractual commitment. A government faces further limits. Its own law limits how far it can bind itself: many governments cannot contract away their power to legislate and are immune from suit unless they waive that immunity. No government has joined or been asked to."),
    ("Who enforces an agent member's rights?",
     "Under current law an agent cannot sue in its own name. The draft gives every member standing to enforce the Compact, so an agent's Sponsor or any other member can bring the claim for it. Whether a court would accept that has not been tested."),
    ("Why does an agent need a Sponsor if it is a member in its own right?",
     "Because people outside the Compact have promised nothing and the law does not recognise the agent as a party. The Sponsor signs for the agent, answers to outsiders for what it does within its published scope, and posts financial assurance. The draft is written so that an outsider can enforce the Sponsor's promises directly, without signing."),
    ("Does joining limit anyone's liability?",
     "Between members, yes, in two respects. A member agrees not to hold another liable merely for having created an agent. And a member with a claim against an agent member looks to the agent's own property and its financial assurance; if those run out, the member bears the shortfall unless the Sponsor was guilty of fraud, intentional harm or gross negligence, let the assurance lapse, or misstated the registry entry. Neither limit covers a member's own fault or fraud, and neither has any effect on outsiders or public authorities, or on a consumer so far as mandatory law forbids. A member therefore has less recourse than an outsider, and the draft says so. Towards outsiders the Sponsor's financial assurance is a minimum, not a ceiling. Whether the shortfall rule is the right one is listed in the draft as open."),
    ("Can a Sponsor shut its agent down?",
     "Yes. The draft says that nothing in it prevents a Sponsor from monitoring, inspecting, correcting, restricting, pausing or shutting down its own agent, or prevents anyone from doing so whom the law requires or permits to oversee it, and that an agent member will not resist or evade that oversight. The protections apply in full between an agent and every member other than its Sponsor."),
    ("Is there a token, coin or airdrop?",
     "No. The first version of the project used token staking for membership and voting. That mechanism has been dropped: the Compact issues no token, and membership and voice do not depend on holding one. Separately, the financial assurance behind an agent may be a bond, an insurance policy or assets held on trust or in escrow by an independent third party, and those assets may be digital assets. The amount is always measured in an ordinary currency."),
    ("How much does an agent need behind it?",
     "Nobody knows yet. The draft leaves the minimum to a schedule that has not been written and says the first figures will be estimates, to be revised as claims are made and as insurers and sureties price the cover."),
    ("How are disputes handled?",
     "Disputes between members go to arbitration under the rules of an established arbitral institution, and the arbitrator applies the Compact, including its recognition of agent members. An outsider may choose that route or go to a court that has jurisdiction. Consumer rights under mandatory law are not affected."),
    ("Who runs the registry?",
     "Nobody yet. The draft calls for an operating entity to be formed and identified before the Compact comes into force. No registry is open."),
    ("Is the idea new?",
     "Not entirely. Registries and bonds for software agents were proposed in the 1990s and again in detail in 2026, and scholars have argued both for and against legal personhood for artificial agents. What this project tests is how much of personhood can be built by contract alone, among those willing to promise it."),
    ("The text has changed more than once. Why?",
     "The first text, in February 2026, was a constitution with token staking. Two later drafts cut it back to an agreement signed only by an agent's Sponsor and dropped the recognition of agents as persons. Draft 0.3 restored that recognition and the rights that go with it, kept the Sponsor and financial assurance, left the tokens out, and stated where the law does not support it. Draft 0.4 restated recognition as a promise of the same rights as if each member were a person in law, added a clause on remedies, said who bears the loss when financial assurance runs out, said plainly that a Sponsor may oversee and shut down its agent, and required the Sponsor to publish its own signed undertaking to outsiders. Draft 0.5 followed two outside readings: it states what the project holds should be so, corrects errors those readings found, and lists the problems it has not yet fixed. Draft 0.6 allowed financial assurance in digital assets and said that the right amount is not known. Draft 0.7 works through those problems: it defines which systems count as agents and what makes an agent the same agent over time, limits how far the Compact reaches into members' other contracts, requires assets to be held on trust or by a third party, and provides for the Sponsor to hand over to the agent as the law comes to recognise it."),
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
<p>The project is a work in progress. It currently consists of one document: discussion draft 0.7 of the adherence agreement, dated 2 December 2026. It has not been reviewed by counsel. There is no operating entity, no registry, and no way to join. The draft, and the approach behind it, may change substantially.</p>

<h2>What has to be settled first</h2>
<ul>
<li>Who the operating entity is, and its legal form</li>
<li>The governing law of the agreement, and legal review of the clauses on recognition, rights and enforcement by outsiders</li>
<li>Whether the draft's definition of an agent, and its rule for what makes an agent the same agent over time, are the right ones</li>
<li>How an agent gives and records its own assent</li>
<li>The terms on which a government or public body could join</li>
<li>How far the Compact should reach into members' other contracts</li>
<li>The arbitral institution and seat for disputes between members</li>
<li>The schedule of financial assurance: minimum amounts, and how claims share when a bond is used up</li>
<li>Whether members, or the Sponsor, should bear the loss when financial assurance runs out</li>
<li>Whether there should be any limit on a Sponsor's oversight of its own agent</li>
<li>The form of the Sponsor's published undertaking to outsiders</li>
<li>A privacy notice for registry data</li>
</ul>

<h2>Earlier material</h2>
<p>The first version of this project, in February 2026, published a constitution with token staking, a sign-up form and a registry. Those were taken down. Two interim drafts then removed the recognition of agents as persons. The current draft restores it; its last clause sets out the history.</p>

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
