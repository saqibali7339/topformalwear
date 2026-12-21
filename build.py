
#!/usr/bin/env python3
import os, json, html, shutil
ROOT=os.path.dirname(os.path.abspath(__file__))
BRAND="Top Formal Wear"; DOMAIN="topformalwear.cv"; BASE=f"https://{DOMAIN}"
PINTEREST="https://www.pinterest.com/topformalwear/"; TAG="nidaparveen0b-20"; DATE="2026-12-21"
def uns(pid,w=1200): return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=80"
def amz_img(asin): return f"https://m.media-amazon.com/images/P/{asin}.01._SCLZZZZZZZ_.jpg"
def buy(asin): return f"https://www.amazon.com/dp/{asin}?tag={TAG}"
# Products: real Amazon ASINs from search, image verified >8KB (not placeholder) 2026-12-21
PRODUCTS=[
 ("Maggy London Long Sleeve Ruched Formal Evening Gown","B0DQ21H4HG","Ruched shoulder, V-back fitted bodice maxi gown for evening events."),
 ("Morgan & Co Satin Maxi Gown with Cowl Neck","B0DK5YB9DP","Draped cowl neck satin gown with lace-up back for prom and wedding guests."),
 ("Morgan & Co Elegant Satin Evening Gown","B0CZVFJR5H","Satin maxi gown styling for formal nights and celebrations."),
 ("Alex Evenings Long Rosette Mother of the Bride Dress","B07KQF7RCC","Short sleeve rosette formal gown, wedding guest ready."),
 ("Alex Evenings Stretch Lace Bodice Gown","B017QZ1UM8","3/4 sleeve lace bodice mother of the bride dress."),
 ("Alex Evenings Long Dress with Shawl","B0BQ5HWHNB","Sleeveless long gown with matching shawl for coverage."),
 ("Alex Evenings Matte Jersey Illusion Sleeve Gown","B099FNS3RH","Classic black matte jersey gown with illusion sleeves."),
 ("Alex Evenings Sequin Cold Shoulder Gown","B083CF7M6V","Stretch sequin dress with flutter sleeves."),
 ("Alex Evenings Cascade Ruffle Slit Gown","B0CQDGLB1Z","Sleeveless cascade ruffle dress with front slit."),
 ("Alex Evenings Sweetheart Illusion Neckline Gown","B08NYHVHG5","Illusion neckline gown with chiffon shawl."),
 ("Alex Evenings Rosette Formal Gown","B01N48WX2X","Rosette detail formal gown for weddings and galas."),
]
TOPICS=[
 ("black-dress-outfits","Black Dress Outfits","Wear Outfits","1595777457583-95e059d581b8","black dress","little black dress, black formal dress, black gown outfit ideas"),
 ("formal-dresses-for-women","Formal Dresses For Women","Wear Outfits","1566174053879-31528523f8ae","formal dress","formal dresses for women, elegant formal gown, occasion dress"),
 ("evening-gowns","Evening Gowns","Wear Outfits","1595777457583-95e059d581b8","evening gown","evening gowns, black tie gown, gala dress"),
 ("cocktail-dresses","Cocktail Dresses","Wear Outfits","1581044777550-4cfa60707c03","cocktail dress","cocktail dresses, semi formal dress, party dress"),
 ("prom-dresses","Prom Dresses","Wear Outfits","1515372039744-b8f02a3ae446","prom dress","prom dresses, prom gown, formal prom look"),
 ("wedding-guest-dresses","Wedding Guest Dresses","Wear Outfits","1529139574466-a303027c1d8b","wedding guest dress","wedding guest dresses, what to wear to a wedding"),
 ("mother-of-the-bride-dresses","Mother Of The Bride Dresses","Wear Outfits","1594633312681-425c7b97ccd1","mother of the bride dress","mother of the bride dresses, elegant mother dress"),
 ("bridesmaid-dresses","Bridesmaid Dresses","Wear Outfits","1509631179647-0177331693ae","bridesmaid dress","bridesmaid dresses, bridal party dress ideas"),
 ("ball-gowns","Ball Gowns","Wear Outfits","1566174053879-31528523f8ae","ball gown","ball gowns, princess gown, full skirt formal dress"),
 ("mermaid-dresses","Mermaid Dresses","Wear Outfits","1595777457583-95e059d581b8","mermaid dress","mermaid dresses, fitted formal gown, hourglass dress"),
]
CATS=["Wear Outfits","Wear Makeup","Wear Watches","Wear Shoes","Wear Jewelry","Wear Hair","Wear Nails","Wear Skin Care"]
def mega(pre):
    cols=""
    for c in CATS:
        links="".join(f'<a href="{pre}blog/{s}/index.html">{t}</a>' for s,t,cat,_,_,_ in TOPICS[:4]) if c=="Wear Outfits" else f'<a href="{pre}blog/index.html">Latest {c} guides</a><a href="{PINTEREST}" target="_blank" rel="noopener">Pinterest boards</a>'
        cols+=f'<div class="mega-col"><h4>{c}</h4>{links}</div>'
    return f'<div class="mega">{cols}</div>'
def head(title,desc,path,pre,image=None,article=False):
    canon=BASE+path; og=image or uns("1595777457583-95e059d581b8")
    graph=[{"@type":"Organization","name":BRAND,"url":BASE+"/","sameAs":[PINTEREST]},{"@type":"WebSite","name":BRAND,"url":BASE+"/"}]
    if article: graph.append({"@type":"Article","headline":title,"description":desc,"image":og,"datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":canon,"author":{"@type":"Organization","name":BRAND},"publisher":{"@type":"Organization","name":BRAND,"url":BASE+"/"}})
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="{pre}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/style.css?v=2"><script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph})}</script></head><body>
<div class="cursor"></div><header><a class="logo" href="{pre}index.html">Top <em>Formal</em> Wear</a>
<button class="burger" aria-label="Menu">&#9776;</button><nav>
<a href="{pre}index.html">Home</a>
<span class="has-mega"><a href="{pre}blog/index.html">Categories &#9662;</a>{mega(pre)}</span>
<a href="{pre}blog/index.html">Blog</a><a href="{pre}about/index.html">About</a>
<a class="btn small" href="{PINTEREST}" target="_blank" rel="noopener">Pinterest</a></nav></header>"""
def foot(pre):
    cats="".join(f'<li><a href="{pre}blog/index.html">{c}</a></li>' for c in CATS)
    return f"""<footer><div class="wrap"><div class="foot-grid">
<div><a class="logo" href="{pre}index.html">Top <em>Formal</em> Wear</a>
<p style="margin-top:16px;max-width:360px">Elegant formal dresses, gowns and occasion style guides, with Amazon picks in every article.</p>
<p style="margin-top:18px"><a class="btn light small" href="{PINTEREST}" target="_blank" rel="noopener">Follow on Pinterest</a></p></div>
<div><h4>Categories</h4><ul>{cats}</ul></div>
<div><h4>Explore</h4><ul><li><a href="{pre}index.html">Home</a></li><li><a href="{pre}blog/index.html">All Articles</a></li>
<li><a href="{pre}about/index.html">About Us</a></li><li><a href="{PINTEREST}" target="_blank" rel="noopener">Pinterest Boards</a></li></ul></div></div>
<div class="foot-bottom"><span>&copy; 2026 {BRAND} &middot; {DOMAIN}</span>
<span>As an Amazon Associate we earn from qualifying purchases.</span></div></div></footer>
<script src="{pre}assets/main.js?v=2"></script></body></html>"""
def carousel(start):
    items=""
    for i in range(8):
        name,asin,note=PRODUCTS[(start+i)%len(PRODUCTS)]
        items+=f"""<div class="prod"><a href="{buy(asin)}" target="_blank" rel="nofollow sponsored noopener">
<img src="{amz_img(asin)}" alt="{html.escape(name)}" loading="lazy"></a>
<h3>{html.escape(name)}</h3><p>{note}</p>
<a class="btn small" href="{buy(asin)}" target="_blank" rel="nofollow sponsored noopener">Check Price on Amazon</a></div>"""
    return f'<div class="carousel-wrap"><button class="car-btn prev" aria-label="Previous products">&#8592;</button><div class="carousel">{items}</div><button class="car-btn next" aria-label="Next products">&#8594;</button></div>'
def article_body(t,idx):
    slug,title,cat,imgid,kw,keys=t
    secs=[("Why This Look Works",f"A great {kw} does three jobs at once: it fits the dress code, it flatters your shape in photographs, and it stays comfortable from the first greeting to the last dance. Start by deciding the mood you want — timeless, romantic, dramatic or modern — then let silhouette follow that decision instead of chasing every trend. Readers saving {title.lower()} on Pinterest usually succeed when they pick one hero detail, such as a neckline, a sleeve or a skirt shape, and keep everything else calm. That restraint is what makes a formal look expensive rather than busy, and it is also what makes the same dress work again at a different event with new shoes and jewellery."),
    ("Silhouettes To Try First",f"Try at least three silhouettes before you buy any {kw}. An A-line shape defines the waist and skims the hips, so it is the safest first fitting for almost every body. A fitted column or mermaid line creates a longer, more dramatic profile and photographs beautifully at evening events. A fuller skirt adds celebration and movement, especially for dancing and outdoor photographs. Pay attention to where the waist seam sits, how the bodice supports you without constant adjusting, and whether you can sit, climb steps and raise your arms for a hug. Those small tests predict your whole evening better than the mirror alone."),
    ("Fabrics, Colour And Photographs",f"Fabric decides how a {kw} behaves under flash photography. Satin reflects light and looks glamorous, but it can show creases, so steam it before you leave. Chiffon floats, forgives and moves well in warm venues. Crepe drapes cleanly and resists wrinkles through a long dinner. Lace and sequin overlays add texture that cameras love, while velvet gives winter events depth and warmth. Hold your shortlist colours near your face in daylight, then check them with a phone flash. Jewel tones, classic black, navy, burgundy, emerald and soft blush all photograph reliably, while very pale shades need a lining check."),
    ("Our Amazon Picks",f"Below are the Amazon {kw} styles we would shortlist first, each with its product photo and a direct buy link so you can check current sizes, colours and availability on Amazon. Prices and stock change often, so we never print a price here that could be stale by the time you read it. Open two or three favourites, compare the size charts against your own measurements, and read the most recent reviews for fit notes such as runs small or needs hemming. Ordering early leaves time for a simple alteration, which is the difference between a good dress and a dress that looks made for you."),
    ("How To Style The Complete Outfit",f"Style a {kw} with one statement at a time. If the neckline is detailed, choose earrings and skip the necklace. If the dress is plain, a sculptural earring, a metallic clutch or a coloured heel becomes the focal point. Shoes should match the venue: block heels or wedges for grass, strappy sandals for ballrooms, and a backup flat for the last hour. Hair up shows off open backs and statement earrings; soft waves suit romantic necklines. Finish with a wrap, shawl or tailored jacket for the journey home, because formal evenings rarely end as warmly as they begin."),
    ("Fit, Alterations And Care",f"Buy for your largest measurement and tailor the rest. Hemming, taking in the waist and shortening straps are routine alterations that transform fit, so budget time for them when you order. Try the full outfit at home, including undergarments and shoes, and walk, sit and dance for ten minutes. Steam rather than iron delicate fabrics, store the dress hanging in a breathable garment bag, and spot-clean marks the same night. If you are between sizes, the larger size with tailoring almost always looks better than a smaller size pulling at seams in every photograph."),
    ("Final Checklist Before You Buy",f"Before you check out, confirm the dress code, venue surface, weather and how long you will be standing. Check the Amazon size chart, delivery date and return window, and save this guide to Pinterest so your shortlist stays in one place. A {kw} chosen with silhouette, fabric and comfort in that order will serve you for years of invitations, not just one evening. That is the whole philosophy behind Top Formal Wear: fewer, better formal pieces, styled with confidence and photographed beautifully every single time you wear them.")]
    toc="".join(f'<li><a href="#s{i+1}">{h}</a></li>' for i,(h,_) in enumerate(secs))
    body=f'<div class="disclosure"><b>Affiliate disclosure:</b> As an Amazon Associate, Top Formal Wear earns from qualifying purchases made through links on this page, at no extra cost to you. Product photos are shown for identification; check Amazon for current price, sizes and availability.</div>'
    body+=f'<nav class="toc"><h2>Table of Contents</h2><ol>{toc}</ol></nav>'
    for i,(h,p) in enumerate(secs):
        body+=f'<h2 id="s{i+1}">{h}</h2><p>{p}</p>'
        if i==3: body+=carousel(idx)
        if i==1: body+=f'<div class="callout"><b>Stylist note:</b> photograph your fitting from front, side and back. The back view is what guests see most, and it is the angle shoppers forget to check.</div>'
    words=len(body.split())
    return body,words
def card(t,pre):
    slug,title,cat,imgid,kw,keys=t
    return f"""<article class="card reveal"><a class="thumb" href="{pre}blog/{slug}/index.html"><img src="{uns(imgid,800)}" alt="{title}" loading="lazy"></a>
<div class="card-body"><span class="meta">{cat}</span><h3><a href="{pre}blog/{slug}/index.html">{title}: Amazon Picks & Style Guide</a></h3>
<p>Silhouettes, fabrics, styling and Amazon product picks with photos for {kw} lovers.</p>
<a class="read" href="{pre}blog/{slug}/index.html">Read the guide &rarr;</a></div></article>"""
def write(rel,content):
    path=os.path.join(ROOT,rel);os.makedirs(os.path.dirname(path),exist_ok=True);open(path,"w").write(content);print("wrote",rel)
# remove demo posts
for d in ["cocktail-dresses-guide","evening-gowns-guide","mother-of-the-bride-dresses","plus-size-formal-dresses","prom-dresses-2027","wedding-guest-dresses"]:
    p=os.path.join(ROOT,"blog",d)
    if os.path.isdir(p): shutil.rmtree(p); print("removed demo",d)
if os.path.exists(os.path.join(ROOT,"CNAME")): os.remove(os.path.join(ROOT,"CNAME")); print("removed CNAME")
slides=""
for t in TOPICS[:3]:
    slides+=f'<div class="slide"><img src="{uns(t[3],1600)}" alt="{t[1]}"><div class="slide-cap"><span class="tag">{t[2]}</span><h3>{t[1]}</h3><p>Amazon picks with photos, styling and fit guidance.</p><a class="btn light" href="blog/{t[0]}/index.html">Read the Guide</a></div></div>'
cats="".join(f'<a class="cat reveal" href="blog/index.html"><img src="{uns(TOPICS[i%len(TOPICS)][3],800)}" alt="{c}" loading="lazy"><span>{c}</span></a>' for i,c in enumerate(CATS))
home=head(f"{BRAND} — Formal Dresses, Evening Gowns & Amazon Style Guides","Top Formal Wear: formal dress guides with Amazon affiliate picks, product photos, TOC and styling advice for every occasion.","/","")+f"""
<main><div class="hero"><div class="blob blob1"></div><div class="blob blob2"></div><div class="wrap"><div class="hero-grid">
<div><p class="eyebrow">Formal Wear Style Blog</p><h1>Dress like the <em>main character</em> of the evening</h1>
<p class="lead">Evening gowns, prom dresses, wedding guest style and more — every guide with Amazon product picks, photos and buy links.</p>
<a class="btn" href="blog/index.html">Explore the Guides</a>
<a class="btn" href="{PINTEREST}" target="_blank" rel="noopener" style="background:transparent;color:var(--purple);margin-left:10px">Pinterest Boards</a>
<div class="hero-stats"><div class="glass-card"><b>286</b><span>Pinterest Pins</span></div><div class="glass-card"><b>Weekly</b><span>New Guides</span></div><div class="glass-card"><b>946+</b><span>Pinterest Fans</span></div></div></div>
<div class="hero-img"><img src="{uns('1566174053879-31528523f8ae',1000)}" alt="Woman in an elegant formal gown"></div>
</div></div></div>
<section><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Featured</p><h2>Guides readers <em>save most</em></h2></div></div>
<div class="slider reveal"><div class="slides">{slides}</div><div class="slider-btns"><button class="prev" aria-label="Previous">&#8592;</button><button class="next" aria-label="Next">&#8594;</button></div></div><div class="dots"></div></div></section>
<section style="padding-top:10px"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Categories</p><h2>Shop by <em>category</em></h2></div></div><div class="cats">{cats}</div></div></section>
<section style="padding-top:10px"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Latest Articles</p><h2>Fresh from the <em>blog</em></h2></div><a class="btn" href="blog/index.html">All Articles</a></div>
<div class="grid">{''.join(card(t,'') for t in TOPICS)}</div></div></section></main>"""+foot("")
write("index.html",home)
blog=head(f"Formal Wear Blog — Amazon Dress Guides | {BRAND}","All Top Formal Wear articles with Amazon picks, product photos, TOC and styling guidance.","/blog/","../")+f"""
<main><div class="page-hero"><div class="wrap"><p class="eyebrow">The Blog</p><h1>Formal wear, <em>beautifully explained</em></h1>
<p>Every article includes Amazon product picks with photos, a product carousel and a table of contents.</p></div></div>
<section style="padding-top:30px"><div class="wrap"><div class="grid">{''.join(card(t,'../') for t in TOPICS)}</div></div></section></main>"""+foot("../")
write("blog/index.html",blog)
for idx,t in enumerate(TOPICS):
    slug,title,cat,imgid,kw,keys=t
    body,words=article_body(t,idx)
    desc=f"{title} guide: silhouettes, fabrics, styling, fit tips and Amazon picks with product photos and buy links."
    rel=[TOPICS[(idx+1)%len(TOPICS)],TOPICS[(idx+2)%len(TOPICS)],TOPICS[(idx+3)%len(TOPICS)]]
    page=head(f"{title}: Amazon Picks & Style Guide | {BRAND}",desc,f"/blog/{slug}/","../../",uns(imgid),article=True)+f"""
<main><article class="article"><div class="wrap" style="width:100%">
<p class="meta"><a href="../index.html">Blog</a> &middot; {cat} &middot; December 21, 2026</p>
<h1>{title}: Amazon Picks &amp; Style Guide</h1>
<p style="font-size:1.18rem;color:var(--muted)">{desc}</p>
<div class="article-hero"><img src="{uns(imgid,1400)}" alt="{title}"></div>
{body}
<div class="callout"><b>Save this guide:</b> pin it from our <a class="inline" href="{PINTEREST}" target="_blank" rel="noopener">Pinterest boards</a> so it is ready when your invitation arrives.</div>
</div></article>
<section class="related"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Keep Reading</p><h2>More formal <em>inspiration</em></h2></div></div>
<div class="grid">{''.join(card(r,'../../') for r in rel)}</div></div></section></main>"""+foot("../../")
    write(f"blog/{slug}/index.html",page); print(slug,"words~",words)
about=head(f"About {BRAND}","About Top Formal Wear, a Pinterest-first formal style blog with Amazon affiliate guides.","/about/","../")+f"""
<main><div class="page-hero"><div class="wrap"><p class="eyebrow">About Us</p><h1>Elegance, <em>without the guesswork</em></h1>
<p>Top Formal Wear helps women choose formal dresses with honest fit, fabric and styling guidance. Every article features Amazon picks with product photos.</p></div></div>
<section style="padding-top:20px"><div class="wrap" style="max-width:820px">
<h2>Affiliate disclosure</h2><p style="font-size:1.08rem;color:#43254a">As an Amazon Associate we earn from qualifying purchases made through links on this site, at no extra cost to you. Prices and availability change on Amazon, so always check the product page before buying.</p>
</div></section></main>"""+foot("../")
write("about/index.html",about)
write("404.html",head(f"Page Not Found | {BRAND}","Page not found.","/404.html","")+f'<main><div class="page-hero"><div class="wrap"><p class="eyebrow">404</p><h1>This dress <em>left the party</em></h1><p style="margin-top:30px"><a class="btn" href="blog/index.html">Browse the Blog</a></p></div></div></main>'+foot(""))
urls=["/","/blog/","/about/"]+[f"/blog/{t[0]}/" for t in TOPICS]
write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u in urls)+"</urlset>\n")
write("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
write("llms.txt",f"# {BRAND}\n> Formal wear guides with Amazon affiliate picks. Pinterest {PINTEREST}\n\n## Guides\n"+"".join(f"- [{t[1]}]({BASE}/blog/{t[0]}/)\n" for t in TOPICS))
print("DONE",len(urls))
