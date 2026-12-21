#!/usr/bin/env python3
"""Top Formal Wear static site generator. Single-source identity below."""
import os, json, html
ROOT=os.path.dirname(os.path.abspath(__file__))
BRAND="Top Formal Wear"; DOMAIN="topformalwear.cv"; BASE=f"https://{DOMAIN}"
PINTEREST="https://www.pinterest.com/topformalwear/"
TAGLINE="Elegant formal dresses, gowns and occasion style guides for women."
DATE="2026-12-21"
def img(pid,w=1200): return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=80"
# All Unsplash photo IDs verified HTTP 200 on 2026-12-21
POSTS=[
 dict(slug="evening-gowns-guide",cat="Evening Gowns",date="December 21, 2026",read="7 min read",
  title="Evening Gowns That Turn Heads: A Complete Style Guide",
  desc="How to choose an evening gown by silhouette, fabric and neckline, plus styling ideas for galas, black-tie events and formal nights.",
  image="1595777457583-95e059d581b8",alt="Woman wearing an elegant floor-length evening gown",
  excerpt="Silhouettes, fabrics and necklines decoded — everything you need to choose an evening gown that feels made for you.",
  body="""
<p>An evening gown is the most dramatic piece most of us will ever wear, and that is exactly why choosing one can feel overwhelming. The good news: once you understand silhouette, fabric and neckline, the right gown almost chooses itself. This guide walks through each decision in the order a stylist would make it.</p>
<h2>Start With Silhouette, Not Colour</h2>
<p>Colour photographs beautifully, but silhouette is what you feel all night. The four shapes that cover nearly every formal wardrobe are the A-line, the mermaid, the ball gown and the column.</p>
<ul>
<li><b>A-line</b> — fitted at the waist, flowing to the floor. Universally flattering and the easiest to move, sit and dance in.</li>
<li><b>Mermaid</b> — sculpted through the body with a flare below the knee. Made for hourglass figures and grand entrances.</li>
<li><b>Ball gown</b> — a fitted bodice over a full skirt. The most formal option; perfect for galas and black-tie weddings.</li>
<li><b>Column / sheath</b> — a clean, straight line from shoulder to hem. Understated, modern and ideal for tall frames.</li>
</ul>
<p>If you are torn between two shapes, our <a class="inline" href="../plus-size-formal-dresses/">plus size formal dresses guide</a> explains how each silhouette behaves on curves, and the same principles apply at every size.</p>
<h2>Fabric Decides the Mood</h2>
<p>Satin reads glamorous and reflects light in photographs, but it shows every seam and crease. Chiffon floats and forgives, making it the friendliest fabric for long evenings. Tulle builds volume without weight, crepe drapes like liquid and rarely wrinkles, and sequinned mesh does the jewellery's job for you. For a winter gala, velvet adds warmth and depth that no other fabric can match.</p>
<div class="callout"><b>Stylist note:</b> hold the fabric up to natural light before you commit. Formal events are photographed with flash, and some pale satins turn transparent under it.</div>
<h2>Necklines and What They Do</h2>
<p>A sweetheart neckline softens strong shoulders. A V-neck lengthens the torso and suits a pendant necklace. Off-the-shoulder styles highlight collarbones and pair beautifully with statement earrings, while a high halter neck draws the eye upward and works wonderfully with an updo. If sleeves matter to you, look at illusion lace or sheer bishop sleeves — they give coverage without heaviness, a trick we also recommend in our <a class="inline" href="../mother-of-the-bride-dresses/">mother of the bride guide</a>.</p>
<h2>Colour Beyond Black</h2>
<p>Black is safe, but deep jewel tones — emerald, burgundy, sapphire, plum — photograph richer and stand out in a sea of dark suits. Blush, champagne and dusty blue suit daytime formality and spring galas. If the invitation says black tie, a floor-length gown in any of these shades is entirely appropriate.</p>
<h2>Finishing Touches</h2>
<p>Keep jewellery to one statement: chandelier earrings <i>or</i> a necklace, rarely both. A small clutch, heeled sandals you can genuinely walk in, and a wrap or faux-fur stole for the journey home complete the look. For shorter hemlines and a different energy altogether, see our <a class="inline" href="../cocktail-dresses-guide/">cocktail dresses guide</a>.</p>
<p>Save your favourite silhouettes to a Pinterest board before you shop — seeing ten gowns side by side makes your taste obvious in seconds. Follow <a class="inline" href="https://www.pinterest.com/topformalwear/" target="_blank" rel="noopener">Top Formal Wear on Pinterest</a> for weekly evening gown edits.</p>"""),
 dict(slug="mother-of-the-bride-dresses",cat="Mother of the Bride",date="December 20, 2026",read="6 min read",
  title="Mother of the Bride Dresses: Elegant, Comfortable, Photo-Ready",
  desc="Mother of the bride dress ideas by season and venue, colours that complement the wedding party, and comfort tips for a long celebration day.",
  image="1594633312681-425c7b97ccd1",alt="Elegant woman in a formal dress suitable for mother of the bride",
  excerpt="You will be in more photographs than almost anyone. Here is how to look elegant from ceremony to last dance — comfortably.",
  body="""
<p>The mother of the bride has one of the hardest briefs in formal dressing: elegant but not bridal, coordinated but not matching, and comfortable for what is often a ten-hour day. These guidelines make the search much simpler.</p>
<h2>Colour: Complement, Don't Compete</h2>
<p>Ask about the bridesmaid colours first, then choose a shade in the same family but clearly different in depth. If the party wears dusty blue, navy or slate looks intentional. Jewel tones — emerald, burgundy, deep plum — suit autumn and winter weddings, while blush, sage, champagne and soft lavender shine in spring and summer. Avoid white, ivory and anything that reads bridal in photographs.</p>
<h2>Length and Venue</h2>
<ul>
<li><b>Ballroom or evening wedding:</b> floor-length gown, the more formal the better.</li>
<li><b>Garden or daytime wedding:</b> midi or tea length in chiffon or lace.</li>
<li><b>Beach or destination:</b> flowing maxi in a breathable fabric, flat or block heels.</li>
</ul>
<p>When in doubt, go longer. A mother of the bride in a full-length dress never looks overdressed; the reverse is not always true.</p>
<h2>Sleeves, Necklines and Confidence</h2>
<p>Most mothers we hear from want some arm coverage without a heavy jacket. Illusion lace sleeves, sheer three-quarter sleeves and elegant capelets all solve this beautifully. A V-neck or scoop neckline keeps the look open and youthful, and a defined waist — through ruching, a sash or a structured bodice — flatters every figure. Our <a class="inline" href="../plus-size-formal-dresses/">plus size formal guide</a> covers structure and support in more depth.</p>
<div class="callout"><b>Comfort check:</b> sit down, raise your arms for a hug, and walk up a step in the fitting room. You will do all three a hundred times on the day.</div>
<h2>Fabrics That Survive the Day</h2>
<p>Chiffon and crepe resist creasing through hours of sitting, standing and dancing. Lace overlays add texture in photographs. Beading looks stunning but adds weight — if the dress feels heavy in the shop, it will feel heavier at hour eight. For evening celebrations, the silhouettes in our <a class="inline" href="../evening-gowns-guide/">evening gowns guide</a> translate perfectly.</p>
<h2>Accessories and Finishing</h2>
<p>A small structured clutch, comfortable heeled sandals (break them in at home first), and jewellery that echoes rather than shouts. If the ceremony is outdoors, a fascinator or elegant hat and a light wrap earn their place. Coordinate loosely with the mother of the groom if you can — similar formality, different colours — and you will both look wonderful in the family portraits.</p>
<p>Browse our mother of the bride boards on <a class="inline" href="https://www.pinterest.com/topformalwear/" target="_blank" rel="noopener">Pinterest</a> for colour stories by season.</p>"""),
 dict(slug="prom-dresses-2027",cat="Prom",date="December 19, 2026",read="6 min read",
  title="Prom Dresses 2027: Trends, Silhouettes and Shopping Timeline",
  desc="Prom dress trends for 2027 — corset bodices, satin, sparkle and two-pieces — plus when to shop, budget-smart tips and styling ideas.",
  image="1515372039744-b8f02a3ae446",alt="Young woman twirling in a flowing prom dress",
  excerpt="Corsets, satin slips and all-over sparkle: the prom silhouettes defining 2027, and when to start shopping.",
  body="""
<p>Prom is the one night where more is genuinely more. The 2027 season is shaping up around sculpted bodices, liquid satin and unapologetic sparkle — here is how to wear each trend and still feel like yourself.</p>
<h2>The Trends Leading 2027</h2>
<ul>
<li><b>Corset bodices</b> — visible boning and lace-up backs give structure and that snatched waistline in every photo.</li>
<li><b>Satin slip gowns</b> — bias-cut, minimal, very red carpet. Cowl necklines lead the pack.</li>
<li><b>All-over sequins</b> — especially in silver, rose gold and deep jewel tones that catch the dance-floor lights.</li>
<li><b>High slits and open backs</b> — drama from one angle, elegance from the other.</li>
<li><b>Ball gown volume</b> — tulle skirts are back for anyone who wants the full fairytale moment.</li>
</ul>
<h2>Choosing Your Silhouette</h2>
<p>Mermaid and fit-and-flare shapes dominate prom for a reason: they photograph dramatically and move well once the flare starts below the knee. A-line dresses suit anyone who plans to dance all night without negotiating with their skirt. Short prom dresses remain a confident choice for a more playful look — our <a class="inline" href="../cocktail-dresses-guide/">cocktail guide</a> has styling ideas that transfer directly.</p>
<h2>When to Shop</h2>
<p>Start browsing three to four months ahead, order at least ten to twelve weeks before prom, and leave three weeks for alterations. Popular styles in popular colours sell out first, and rush alterations cost more. If you are shopping with friends, a shared Pinterest board prevents accidental twinning.</p>
<div class="callout"><b>Budget-smart tip:</b> last season's designer styles are discounted hardest in January and February. A timeless satin gown never looks dated.</div>
<h2>Colour Stories That Photograph Best</h2>
<p>Red, emerald and royal blue pop against every backdrop. Blush and champagne glow in golden-hour photos. Black with sparkle reads sophisticated rather than plain. Whatever you choose, test it with flash — some fabrics shine in ways you will not expect.</p>
<h2>Shoes, Hair and the Final Layer</h2>
<p>Strappy heels you have practised in, a mini bag that fits phone and lip gloss, and hair that survives humidity. Bring a wrap for photos outside and flat shoes for the last hour — future you says thanks. For more gown inspiration, our <a class="inline" href="../evening-gowns-guide/">evening gowns guide</a> is full of red-carpet silhouettes that work for prom too.</p>
<p>Save your shortlist from our prom boards on <a class="inline" href="https://www.pinterest.com/topformalwear/" target="_blank" rel="noopener">Pinterest</a> and share it with your group chat.</p>"""),
 dict(slug="cocktail-dresses-guide",cat="Cocktail Dresses",date="December 18, 2026",read="5 min read",
  title="Cocktail Dresses: The Complete Guide to Semi-Formal Style",
  desc="What counts as cocktail attire, the best cocktail dress lengths and fabrics, and how to style one dress for parties, dinners and weddings.",
  image="1581044777550-4cfa60707c03",alt="Woman in a chic cocktail dress with pink tones",
  excerpt="Knee-length, midi or mini? Decoding cocktail attire so you are perfectly dressed for every semi-formal invitation.",
  body="""
<p>"Cocktail attire" is the most common — and most confusing — dress code on invitations. It sits between smart casual and black tie: polished, party-ready, but not a floor-length gown. Here is how to nail it every time.</p>
<h2>Length Rules, Simplified</h2>
<ul>
<li><b>Mini</b> — above the knee; youthful and party-forward, best for evening events and younger crowds.</li>
<li><b>Knee-length</b> — the classic cocktail length; appropriate everywhere from office parties to weddings.</li>
<li><b>Midi / tea length</b> — below the knee to mid-calf; elegant, modern and the safest choice when unsure.</li>
</ul>
<p>If the event is a wedding, check our <a class="inline" href="../wedding-guest-dresses/">wedding guest dresses guide</a> for colour etiquette before you commit.</p>
<h2>Fabrics That Say "Party"</h2>
<p>Sequins, satin, velvet, lace and structured crepe all read cocktail. Cotton jersey and casual linen read daytime, no matter the cut. A simple silhouette in a rich fabric always beats a complicated silhouette in a flat one. For winter events, velvet in burgundy or forest green is unbeatable; for summer, chiffon and satin in bright or pastel shades keep things light.</p>
<h2>Silhouettes Worth Owning</h2>
<p>A wrap dress flatters nearly everyone and adjusts after dinner. A fit-and-flare gives vintage charm and dance-floor freedom. A bodycon midi in structured fabric looks sleek and modern. And a slip dress layered with a blazer or sheer top stretches across three seasons — the hardest-working piece in a formal wardrobe.</p>
<div class="callout"><b>One dress, three events:</b> change the shoes, jewellery and hair, and a plain satin midi becomes a wedding guest look, a dinner look and a party look.</div>
<h2>Styling the Details</h2>
<p>Heeled sandals or pointed pumps, a clutch or mini bag, and one piece of statement jewellery. Bare legs in summer, sheer tights in winter. A tailored blazer or cropped jacket over the shoulders handles chilly venues without hiding the dress. When the invitation upgrades to black tie optional, step up to the gowns in our <a class="inline" href="../evening-gowns-guide/">evening gowns guide</a>.</p>
<h2>Colours by Occasion</h2>
<p>Black is timeless but add texture so it does not disappear in photos. Jewel tones suit evening; pastels and florals suit daytime. Metallics — gold, silver, rose — are made for celebration season. Build a small rotation of two or three cocktail dresses and you are covered for a year of invitations.</p>
<p>Find fresh cocktail styling weekly on our <a class="inline" href="https://www.pinterest.com/topformalwear/" target="_blank" rel="noopener">Pinterest boards</a>.</p>"""),
 dict(slug="wedding-guest-dresses",cat="Wedding Guest",date="December 17, 2026",read="6 min read",
  title="Wedding Guest Dresses: What to Wear to Every Kind of Wedding",
  desc="Wedding guest dress ideas by dress code, season and venue — plus the colours to avoid and how to be comfortable from ceremony to reception.",
  image="1529139574466-a303027c1d8b",alt="Woman in an elegant dress suitable for a wedding guest",
  excerpt="Black tie, garden party or beach ceremony — dress codes decoded, with colours to wear and colours to skip.",
  body="""
<p>Being a wedding guest means dressing for someone else's photographs. The goal is to look polished, respect the dress code, and never upstage the couple. These rules cover every invitation you will receive this year.</p>
<h2>Decode the Dress Code</h2>
<ul>
<li><b>Black tie:</b> floor-length gown. See our <a class="inline" href="../evening-gowns-guide/">evening gowns guide</a> for silhouettes.</li>
<li><b>Black tie optional / formal:</b> long gown or an elegant midi.</li>
<li><b>Cocktail:</b> knee-length to midi party dress — our <a class="inline" href="../cocktail-dresses-guide/">cocktail guide</a> has you covered.</li>
<li><b>Semi-formal / dressy casual:</b> midi dress, jumpsuit or a polished two-piece.</li>
<li><b>Beach formal:</b> flowing maxi in breathable fabric, wedges or dressy flats.</li>
</ul>
<h2>Colours to Wear — and Avoid</h2>
<p>Skip white, ivory, cream and anything that could read bridal in a photograph. Be cautious with the bridesmaid colour if you know it. Everything else is fair game: jewel tones for evening, pastels and florals for daytime, black is acceptable at most modern weddings especially in the evening — add colourful accessories to keep it celebratory.</p>
<h2>By Season</h2>
<p><b>Spring:</b> florals, sage, dusty blue, blush. <b>Summer:</b> bright chiffon, satin slips, breathable fabrics and sun-friendly necklines. <b>Autumn:</b> burgundy, rust, emerald, velvet touches. <b>Winter:</b> deep jewel tones, sequins, long sleeves and a proper wrap or faux-fur layer for photographs outside.</p>
<div class="callout"><b>Venue check:</b> grass means block heels or wedges; a church ceremony may mean covered shoulders. Two minutes of planning saves an evening of discomfort.</div>
<h2>Comfort Is Part of the Dress Code</h2>
<p>You will sit through a ceremony, stand through photos, eat a three-course meal and dance. Choose a dress you can do all four in. Wrap styles and A-line skirts are forgiving; structured bodices give support. Break in your shoes, pack blister plasters, and bring a small clutch that fits the essentials.</p>
<h2>Plus Size and Maternity Guests</h2>
<p>Empire waists, wrap bodices and flowing chiffon skirts are beautiful and practical choices — our <a class="inline" href="../plus-size-formal-dresses/">plus size formal guide</a> goes deeper on structure and fabrics. The same silhouettes work wonderfully through pregnancy with a little extra room in the skirt.</p>
<p>Save wedding guest looks by season from our <a class="inline" href="https://www.pinterest.com/topformalwear/" target="_blank" rel="noopener">Pinterest boards</a> before your next invitation arrives.</p>"""),
 dict(slug="plus-size-formal-dresses",cat="Plus Size Formal",date="December 16, 2026",read="7 min read",
  title="Plus Size Formal Dresses: Silhouettes, Support and Styling",
  desc="Plus size formal dress guide — the most flattering silhouettes, structured fabrics, necklines and support tips for gowns and cocktail dresses.",
  image="1509631179647-0177331693ae",alt="Confident woman wearing a beautiful formal dress",
  excerpt="Structure, drape and confidence: how to choose plus size gowns and cocktail dresses that fit beautifully and feel amazing.",
  body="""
<p>Great formal dressing is about architecture, not hiding. The right structure, fabric and neckline make a plus size gown look tailored and feel secure all evening. Here is what actually works, silhouette by silhouette.</p>
<h2>Silhouettes That Shine</h2>
<ul>
<li><b>A-line</b> — defines the waist and skims the hips; the most reliable formal shape at any size.</li>
<li><b>Empire waist</b> — gathers under the bust and flows down; elegant, comfortable and lovely for evening events.</li>
<li><b>Wrap bodice</b> — creates a V-neckline and a defined waist in one move.</li>
<li><b>Mermaid with structure</b> — with boning and a supportive bodice, curves look sculpted rather than squeezed.</li>
<li><b>Ball gown</b> — drama and balance, especially for taller frames and black-tie events.</li>
</ul>
<h2>Fabric and Structure Matter Most</h2>
<p>Structured fabrics — crepe, mikado, satin with body, beaded mesh over lining — hold their shape and smooth the line of the dress. Very thin, clingy jersey shows every undergarment seam. Ruching across the midsection is a designer's gift: it adds texture, camouflages and looks intentional. A lined bodice with boning or built-in cups changes everything about how a gown feels by hour three.</p>
<div class="callout"><b>Fit first:</b> buy for your largest measurement and tailor the rest. A $40 alteration makes a dress look custom; squeezing into a smaller size never does.</div>
<h2>Necklines and Sleeves</h2>
<p>V-necks and sweetheart necklines open the chest and balance proportions. Off-the-shoulder styles highlight collarbones beautifully. If you prefer arm coverage, sheer illusion sleeves, flutter sleeves and capelets give it without bulk — the same options we recommend for <a class="inline" href="../mother-of-the-bride-dresses/">mothers of the bride</a>. Straps with width, or a structured strapless bodice, beat thin spaghetti straps for support.</p>
<h2>Support Underneath</h2>
<p>The right foundation is invisible architecture: a longline strapless bra or bustier for gowns, smoothing shorts to prevent thigh rub on the dance floor, and shapewear only if it is genuinely comfortable. You should be able to sit, eat and breathe — formal does not mean suffering.</p>
<h2>Colour and Embellishment</h2>
<p>Wear the colour you love. Jewel tones, metallics, florals and sequins all belong in a plus size formal wardrobe; black is a choice, not a requirement. Beading concentrated at the bodice draws the eye upward, while an all-over sparkle gown makes an unforgettable entrance — see the trends in our <a class="inline" href="../prom-dresses-2027/">prom guide</a> for sparkle done right at every age.</p>
<h2>Shopping Smarter</h2>
<p>Look for brands that design in extended sizes rather than simply scaling up — pattern grading changes fit dramatically. Check size charts against your measurements, read reviews for "runs small" warnings, and order early enough for alterations. For wedding invitations, pair this guide with our <a class="inline" href="../wedding-guest-dresses/">wedding guest dress codes</a>.</p>
<p>Our <a class="inline" href="https://www.pinterest.com/topformalwear/" target="_blank" rel="noopener">Pinterest boards</a> feature plus size formal edits every week — save the silhouettes that speak to you.</p>"""),
]
CATS=[("Evening Gowns","evening-gowns-guide","1595777457583-95e059d581b8"),
("Mother of the Bride","mother-of-the-bride-dresses","1594633312681-425c7b97ccd1"),
("Prom Dresses","prom-dresses-2027","1515372039744-b8f02a3ae446"),
("Cocktail Dresses","cocktail-dresses-guide","1581044777550-4cfa60707c03"),
("Wedding Guest","wedding-guest-dresses","1529139574466-a303027c1d8b"),
("Plus Size Formal","plus-size-formal-dresses","1509631179647-0177331693ae")]

def head(title,desc,path,pre,image=None,article=False):
    canon=BASE+path
    og=image or img("1595777457583-95e059d581b8")
    schema={"@context":"https://schema.org","@graph":[
      {"@type":"Organization","name":BRAND,"url":BASE+"/","sameAs":[PINTEREST],"description":TAGLINE},
      {"@type":"WebSite","name":BRAND,"url":BASE+"/"}]}
    if article:
        schema["@graph"].append({"@type":"Article","headline":title,"description":desc,"image":og,
          "datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":canon,
          "author":{"@type":"Organization","name":BRAND},"publisher":{"@type":"Organization","name":BRAND,"url":BASE+"/"}})
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="p:domain_verify" content="">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='46' fill='%233b1042'/><text x='50' y='66' font-size='52' text-anchor='middle' fill='%23f9d9e2' font-family='Georgia'>T</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/style.css?v=1">
<script type="application/ld+json">{json.dumps(schema)}</script>
</head><body>
<div class="cursor"></div>
<header>
<a class="logo" href="{pre}index.html">Top <em>Formal</em> Wear</a>
<button class="burger" aria-label="Menu">&#9776;</button>
<nav>
<a href="{pre}index.html">Home</a>
<a href="{pre}blog/index.html">Blog</a>
<a href="{pre}blog/evening-gowns-guide/index.html">Gowns</a>
<a href="{pre}blog/prom-dresses-2027/index.html">Prom</a>
<a href="{pre}about/index.html">About</a>
<a class="btn small" href="{PINTEREST}" target="_blank" rel="noopener">Pinterest</a>
</nav></header>
"""
def foot(pre):
    cats="".join(f'<li><a href="{pre}blog/{s}/index.html">{n}</a></li>' for n,s,_ in CATS)
    return f"""
<footer><div class="wrap">
<div class="foot-grid">
<div><a class="logo" href="{pre}index.html">Top <em>Formal</em> Wear</a>
<p style="margin-top:16px;max-width:360px">{TAGLINE} New style guides and dress edits every week, saved first to Pinterest.</p>
<p style="margin-top:18px"><a class="btn light small" href="{PINTEREST}" target="_blank" rel="noopener">Follow on Pinterest</a></p></div>
<div><h4>Categories</h4><ul>{cats}</ul></div>
<div><h4>Explore</h4><ul>
<li><a href="{pre}index.html">Home</a></li>
<li><a href="{pre}blog/index.html">All Articles</a></li>
<li><a href="{pre}about/index.html">About Us</a></li>
<li><a href="{PINTEREST}" target="_blank" rel="noopener">Pinterest Boards</a></li>
</ul></div></div>
<div class="foot-bottom"><span>&copy; 2026 {BRAND} &middot; {DOMAIN}</span>
<span>Affiliate disclosure: some links may earn a commission at no extra cost to you.</span></div>
</div></footer>
<script src="{pre}assets/main.js?v=1"></script>
</body></html>"""
def card(p,pre):
    return f"""<article class="card reveal">
<a class="thumb" href="{pre}blog/{p['slug']}/index.html"><img src="{img(p['image'],800)}" alt="{html.escape(p['alt'])}" loading="lazy"></a>
<div class="card-body"><span class="meta">{p['cat']} &middot; {p['read']}</span>
<h3><a href="{pre}blog/{p['slug']}/index.html">{p['title']}</a></h3>
<p>{p['excerpt']}</p>
<a class="read" href="{pre}blog/{p['slug']}/index.html">Read the guide &rarr;</a></div></article>"""
def newsletter():
    return """<section><div class="wrap"><div class="newsletter reveal">
<p class="eyebrow" style="color:#f3b8cb">The Formal Edit</p>
<h2>One beautiful dress idea, <em>every week</em></h2>
<p>Join readers who plan their occasion wardrobe with our weekly edits — gowns, prom looks, wedding guest style and more, curated on Pinterest.</p>
<form><input type="email" required placeholder="Your email address" aria-label="Email address">
<button class="btn light" type="submit">Join Free</button></form>
<p class="note">No spam, ever. Weekly edits are posted first on Pinterest.</p>
</div></div></section>"""
def write(rel,content):
    path=os.path.join(ROOT,rel);os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,"w").write(content);print("wrote",rel)

# HOME
slides=""
for p in POSTS[:3]:
    slides+=f"""<div class="slide"><img src="{img(p['image'],1600)}" alt="{html.escape(p['alt'])}">
<div class="slide-cap"><span class="tag">{p['cat']}</span><h3>{p['title']}</h3><p>{p['excerpt']}</p>
<a class="btn light" href="blog/{p['slug']}/index.html">Read the Guide</a></div></div>"""
cats="".join(f'<a class="cat reveal" href="blog/{s}/index.html"><img src="{img(i,800)}" alt="{n} dresses" loading="lazy"><span>{n}</span></a>' for n,s,i in CATS)
cards="".join(card(p,"") for p in POSTS)
marquee=" &nbsp;&#10022;&nbsp; ".join(["Evening Gowns","Prom 2027","Mother of the Bride","Cocktail Dresses","Wedding Guest Style","Plus Size Formal"]*2)
home=head(f"{BRAND} — Formal Dresses, Evening Gowns & Occasion Style Guides",
 "Top Formal Wear is a style blog for women: evening gowns, prom dresses, mother of the bride, cocktail and wedding guest dresses, plus size formal guides.",
 "/","")+f"""
<main>
<div class="hero"><div class="blob blob1"></div><div class="blob blob2"></div>
<div class="wrap"><div class="hero-grid">
<div><p class="eyebrow">Formal Wear Style Blog</p>
<h1>Dress like the <em>main character</em> of the evening</h1>
<p class="lead">Evening gowns, prom dresses, mother of the bride elegance and wedding guest style — honest, practical guides that help you choose a dress you will love in every photograph.</p>
<a class="btn" href="blog/index.html">Explore the Guides</a>
<a class="btn" href="{PINTEREST}" target="_blank" rel="noopener" style="background:transparent;color:var(--purple);margin-left:10px">Pinterest Boards</a>
<div class="hero-stats">
<div class="glass-card"><b>6</b><span>Style Guides</span></div>
<div class="glass-card"><b>Weekly</b><span>New Edits</span></div>
<div class="glass-card"><b>946+</b><span>Pinterest Fans</span></div>
</div></div>
<div class="hero-img"><img src="{img('1566174053879-31528523f8ae',1000)}" alt="Woman in an elegant formal gown"></div>
</div></div></div>
<div class="marquee"><div class="marquee-track"><span>{marquee}</span><span>{marquee}</span></div></div>
<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Featured</p><h2>Guides readers <em>save most</em></h2></div>
<p>Our most-loved formal wear guides, pinned and re-pinned by women planning their next big evening.</p></div>
<div class="slider reveal"><div class="slides">{slides}</div>
<div class="slider-btns"><button class="prev" aria-label="Previous">&#8592;</button><button class="next" aria-label="Next">&#8594;</button></div></div>
<div class="dots"></div>
</div></section>
<section style="padding-top:10px"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Browse by Occasion</p><h2>Find your <em>moment</em></h2></div></div>
<div class="cats">{cats}</div>
</div></section>
<section style="padding-top:10px"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Latest Articles</p><h2>Fresh from the <em>blog</em></h2></div>
<a class="btn" href="blog/index.html">All Articles</a></div>
<div class="grid">{cards}</div>
</div></section>
{newsletter()}
</main>"""+foot("")
write("index.html",home)

# BLOG LISTING
blog=head(f"Formal Wear Blog — Dress Guides & Style Tips | {BRAND}",
 "All Top Formal Wear guides: evening gowns, prom dresses, mother of the bride, cocktail dresses, wedding guest and plus size formal style.",
 "/blog/","../")+f"""
<main><div class="page-hero"><div class="wrap">
<p class="eyebrow">The Blog</p><h1>Formal wear, <em>beautifully explained</em></h1>
<p>Practical, honest guides for every occasion on your calendar — from black-tie galas to garden weddings.</p>
</div></div>
<section style="padding-top:30px"><div class="wrap"><div class="grid">
{''.join(card(p,'../') for p in POSTS)}
</div></div></section>
{newsletter()}
</main>"""+foot("../")
write("blog/index.html",blog)

# POSTS
for i,p in enumerate(POSTS):
    rel=[POSTS[(i+1)%len(POSTS)],POSTS[(i+2)%len(POSTS)],POSTS[(i+3)%len(POSTS)]]
    page=head(f"{p['title']} | {BRAND}",p['desc'],f"/blog/{p['slug']}/","../../",img(p['image']),article=True)+f"""
<main><article class="article"><div class="wrap" style="width:100%">
<p class="meta"><a href="../index.html">Blog</a> &middot; {p['cat']} &middot; {p['date']} &middot; {p['read']}</p>
<h1>{p['title']}</h1>
<p style="font-size:1.18rem;color:var(--muted)">{p['excerpt']}</p>
<div class="article-hero"><img src="{img(p['image'],1400)}" alt="{html.escape(p['alt'])}"></div>
{p['body']}
<div class="callout"><b>Save this guide:</b> pin it from our <a class="inline" href="{PINTEREST}" target="_blank" rel="noopener">Pinterest boards</a> so it is ready when your invitation arrives.</div>
</div></article>
<section class="related"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Keep Reading</p><h2>More formal <em>inspiration</em></h2></div></div>
<div class="grid">{''.join(card(r,'../../') for r in rel)}</div>
</div></section>
{newsletter()}
</main>"""+foot("../../")
    write(f"blog/{p['slug']}/index.html",page)

# ABOUT
about=head(f"About {BRAND} — Our Formal Wear Style Philosophy",
 "About Top Formal Wear: a Pinterest-first style blog helping women choose elegant formal dresses for galas, prom, weddings and celebrations.",
 "/about/","../")+f"""
<main><div class="page-hero"><div class="wrap">
<p class="eyebrow">About Us</p><h1>Elegance, <em>without the guesswork</em></h1>
<p>{BRAND} began as a Pinterest board of dresses we could not stop saving. It grew into a style blog for women who want honest, practical guidance before a big evening.</p>
</div></div>
<section style="padding-top:20px"><div class="wrap" style="max-width:820px">
<h2>What we do</h2>
<p style="margin-bottom:18px;font-size:1.08rem;color:#43254a">We publish in-depth guides on evening gowns, prom dresses, mother of the bride style, cocktail dresses, wedding guest etiquette and plus size formal dressing. Every guide focuses on fit, fabric and confidence — the things that decide whether a dress feels wonderful at hour one and hour eight.</p>
<h2>How we work</h2>
<p style="margin-bottom:18px;font-size:1.08rem;color:#43254a">Our readers discover us on <a class="inline" href="{PINTEREST}" target="_blank" rel="noopener" style="color:var(--purple2);text-decoration:underline">Pinterest</a>, where we post weekly dress edits by occasion and season. Some links on this site are affiliate links; if you buy through them we may earn a commission at no extra cost to you. That never changes what we recommend — we only feature styles we would save to our own boards.</p>
<h2>Start here</h2>
<p style="font-size:1.08rem;color:#43254a">New to formal dressing? Begin with our <a class="inline" href="../blog/evening-gowns-guide/index.html" style="color:var(--purple2);text-decoration:underline">evening gowns guide</a>, then browse <a class="inline" href="../blog/index.html" style="color:var(--purple2);text-decoration:underline">all articles</a> by occasion.</p>
</div></section>
{newsletter()}
</main>"""+foot("../")
write("about/index.html",about)

# 404
nf=head(f"Page Not Found | {BRAND}","This page could not be found. Browse our formal wear guides instead.","/404.html","")+f"""
<main><div class="page-hero"><div class="wrap">
<p class="eyebrow">404</p><h1>This dress <em>left the party</em></h1>
<p>The page you are looking for does not exist. Our latest guides are waiting for you.</p>
<p style="margin-top:30px"><a class="btn" href="blog/index.html">Browse the Blog</a></p>
</div></div></main>"""+foot("")
write("404.html",nf)

urls=["/","/blog/","/about/"]+[f"/blog/{p['slug']}/" for p in POSTS]
write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
 "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u in urls)+"</urlset>\n")
write("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
write("llms.txt",f"""# {BRAND}
> {TAGLINE} Pinterest-first blog at {BASE} — follow {PINTEREST}

## Guides
"""+"".join(f"- [{p['title']}]({BASE}/blog/{p['slug']}/): {p['desc']}\n" for p in POSTS)+f"""
## Pages
- [Blog]({BASE}/blog/)
- [About]({BASE}/about/)
""")
write("CNAME",DOMAIN+"\n")
write("README.md",f"# {BRAND}\n\nStatic formal wear blog for {BASE} (GitHub Pages, custom domain {DOMAIN}).\nPinterest: {PINTEREST}\n\nRegenerate with `python3 build.py`.\n")
print("DONE",len(urls),"urls")
