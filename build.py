from pathlib import Path
from urllib.parse import quote
from html import escape as e
C='https://www.instagram.com/caked_by_amna/'
ADDR='23 Murugan Place, Wellawatte, Colombo 06, Sri Lanka'
Q=quote('Caked by Amna, '+ADDR)
MAP='https://www.google.com/maps/search/?api=1&query='+Q
MAPFRAME='https://maps.google.com/maps?q='+Q+'&z=16&output=embed'
NAV=[('index.html','Home'),('cakes.html','Cakes'),('gallery.html','Gallery'),('order.html','Order on WhatsApp'),('visit.html','Visit')]
POSTS=[
 ('p','DeNwo40h0Qn','Wedding cake with baby’s breath','Wedding'),
 ('p','DeNxfX9hinR','Wedding collection detail','Wedding'),
 ('p','DeNxHOYBxc5','From the wedding collection','Wedding'),
 ('p','Ddz5yF-BabG','A wedding centrepiece','Wedding'),
 ('reel','DgJ6Vaxteaw','The “Gal” cake','Film'),
 ('p','DfmAkrnzEUk','Chocolate confections','Confections'),
 ('p','DfT790qTyzs','A festive cake from the collection','Confections'),
 ('reel','Dfl_wQGTGPu','Chocolate bomb in motion','Film'),
 ('reel','DfG5BBVTFGi','Mithai cupcake collection','Film'),
 ('p','DgJ6_P9t_RI','Floral styling from the collection','Wedding'),
 ('p','DgJ3KBozLXk','From the sculptural collection','Design'),
 ('reel','DeGhHxkzW1h','From the cake studio','Film'),

]
def button(url,label,outline=False):
 return f'<a class="btn{" outline" if outline else ""}" href="{e(url)}">{e(label)}</a>'
def ext(url,label,cl='source'):
 return f'<a class="{cl}" href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a>'
def tile(post,eager=False,cls=''):
 k,i,label,tag=post
 return f'<figure class="post {cls}" data-kind="{tag}"><div class="post-media"><iframe src="https://www.instagram.com/{k}/{i}/embed/" title="{e(label)} on Instagram" loading="{"eager" if eager else "lazy"}" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe></div><figcaption><span><small>{tag}</small><strong>{e(label)}</strong></span>{ext(C+k+"/"+i+"/","Original post")}</figcaption></figure>'
def root(file,title,desc,body):
 nav=''.join(f'<a href="{href}"{" aria-current=page" if file==href else ""}>{label}</a>' for href,label in NAV)
 Path(file).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#2e1822"><title>{e(title)} | Caked by Amna</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Manrope:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/atelier-media.css"><script defer src="assets/atelier-media.js"></script></head><body><a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="wrap bar"><a class="brand" href="index.html" aria-label="Caked by Amna home">Caked<i> by Amna</i><small>COLOMBO</small></a><nav aria-label="Main navigation">{nav}</nav>{button('#order' if file=='index.html' else 'order.html','Order on WhatsApp')}</div></header><div class="notice">Unofficial website concept · Inquiries are not confirmed orders</div>
<main id="main">{body}</main><footer><div class="wrap foot"><a class="brand" href="index.html">Caked<i> by Amna</i></a><p>23 Murugan Place · Wellawatte, Colombo 06<br>Independent design concept. Not the official bakery site.</p>{ext(C,'@caked_by_amna')}</div></footer></body></html>''')
def intro(ey,title,copy):
 return f'<section class="intro"><div class="wrap"><p class="kicker">{ey}</p><h1>{title}</h1><p class="lead">{copy}</p></div></section>'
def cta(title,copy):
 return f'<section class="closing"><div class="wrap"><p class="kicker">Your date. Your design.</p><h2>{title}</h2><p>{copy}</p>{button("order.html","Create a cake brief")}</div></section>'
def category(title,description,slug):
 return f'<article class="category"><h3>{title}</h3><p>{description}</p>{button("order.html?occasion="+slug,"Plan this cake",True)}</article>'
form='''<form id="brief"><p class="kicker">Cake inquiry</p><h2>Build your order inquiry.</h2><label>Your name <small>Optional</small><input name="name" autocomplete="given-name" maxlength="60" placeholder="Your name"></label><div class="fields"><label>Occasion<select name="occasion" required><option value="">Choose one</option><option>Wedding or engagement</option><option>Birthday or celebration</option><option>Miniatures or confections</option><option>Other</option></select></label><label>Event date<input type="date" name="date" required></label></div><div class="fields"><label>Servings or pieces<input type="number" name="servings" min="1" max="10000" step="1" placeholder="e.g. 24" required></label><label>Collection preference<select name="collection"><option>Please advise</option><option>Pickup</option><option>Ask about delivery</option></select></label></div><label>Design, flavour or dietary notes <small>Optional</small><textarea name="notes" rows="4" maxlength="420" placeholder="Colours, reference link, or a flavour you’d like to ask about"></textarea></label><button class="btn" type="submit">Prepare WhatsApp order</button><p class="muted">This demo doesn’t store your details or send anything automatically.</p>
<section id="draft" hidden><h3>Review your inquiry</h3><label for="draft-text" class="sr">WhatsApp message preview</label><textarea id="draft-text" rows="7" readonly></textarea><div class="actions"><a class="btn" id="whatsapp" target="_blank" rel="noopener noreferrer">Open WhatsApp</a><button type="button" class="btn outline" id="copy">Copy inquiry</button></div><p class="muted">WhatsApp opens a draft. Check it and tap Send to share your inquiry with Caked by Amna.</p><p role="status" id="copy-status"></p></section></form>'''
root('index.html','Custom cakes in Wellawatte','A design concept for Caked by Amna’s custom cake and confection business in Colombo.',f'''
<section class="hero" aria-labelledby="home-title"><div class="wrap hero-grid"><div class="hero-copy"><p class="kicker">Custom cakes & confections · Colombo 06</p><h1 id="home-title">A cake made<br>for <em>your moment.</em></h1><p class="lead">A wedding centrepiece. A birthday surprise. Something that makes the table yours.</p><div class="actions">{button('#order','Order on WhatsApp')}{button('#cake-photos','See the cakes',True)}</div></div>{tile(POSTS[0],True,'hero-post')}</div></section>
<ul class="ribbon wrap"><li>Designed around your occasion</li><li>Wellawatte, Colombo 06</li><li>Inquiries by WhatsApp</li></ul>
<section class="section wrap home-gallery" id="cake-photos"><div class="section-head"><div><p class="kicker">Cake photographs</p><h2>Look a little <em>closer.</em></h2></div><p>Wedding tiers, celebration cakes and confections from Amna’s original posts.</p></div><div class="gallery three">{''.join(tile(x) for x in POSTS if x[0]=='p' and x!=POSTS[0])}</div><div class="actions">{button('gallery.html','Browse the full gallery',True)}</div></section>
<section class="band home-films" id="cake-films"><div class="wrap"><div class="section-head"><div><p class="kicker">Cake films</p><h2>See it <em>in motion.</em></h2></div><p>Tap Play on a reel to watch here.</p></div><div class="gallery three">{''.join(tile(x) for x in POSTS if x[0]=='reel')}</div></div></section>
<section class="section wrap order-grid home-order" id="order"><aside class="order-note"><p class="kicker">Order on WhatsApp</p><h2>A cake for <em>your date.</em></h2><p>Tell Caked by Amna when, how many, and what you have in mind. We’ll prepare one message with the details so you can open WhatsApp and send it yourself.</p><p>The bakery confirms availability and price. No payments or bookings happen on this demo.</p></aside>{form}</section>
<a class="btn quick-order" href="#order">Order on WhatsApp</a>
''')
root('cakes.html','Cakes & confections','Explore custom wedding, celebration and miniature cakes from Caked by Amna.',intro('Pick a starting point','Cakes for <em>your occasion.</em>','Use these ideas to start a conversation. The bakery confirms flavours, pricing, availability, and serving options.')+f'''
<section class="section wrap"><div class="cards">{category('Wedding & engagement','Bring the mood, floral palette, and number of guests. Ask the bakery what scale and finishes work for your venue.','wedding')}{category('Birthdays & celebrations','Think about the person, their favourite colours, and the design they’d love to see.','birthday')}{category('Miniatures & confections','Ask about a selection for sharing, gifting, or putting together a dessert table.','confections')}</div></section>
<section class="band"><div class="wrap"><div class="section-head"><h2>From Amna’s feed.</h2><p>Examples of past work, not a fixed menu.</p></div><div class="gallery two">{tile(POSTS[1])}{tile(next(x for x in POSTS if x[1]=='DfmAkrnzEUk'))}</div></div></section>
<section class="section wrap"><div class="section-head"><h2>Before you ask.</h2></div><div class="accord"><details><summary>Can I send a reference photo?</summary><p>Yes. Include a link in the brief or attach your photo in WhatsApp. Keep the design as inspiration and let the baker confirm what’s possible.</p></details><details><summary>What about dietary requirements?</summary><p>Include them in your brief and ask the bakery to confirm what it can accommodate before you commit.</p></details></div></section>'''+cta('Make it <em>personal.</em>','Share the practical details before you discuss the final design.'))
root('gallery.html','Original Instagram portfolio','Original cake portraits and reels from Caked by Amna.',intro('Original photos and films','The <em>cake book.</em>','Browse wedding cakes, confections and reels from the original Caked by Amna Instagram feed.')+f'''
<section class="section wrap"><div class="gallery-toolbar"><div class="filters" aria-label="Filter gallery">{''.join(f'<button type="button" data-filter="{z}" aria-pressed="{str(z=="All").lower()}">{z}</button>' for z in ('All','Wedding','Confections','Design','Film'))}</div><p id="gallery-status" role="status"></p></div><div class="gallery three" id="portfolio">{''.join(tile(z) for z in POSTS)}</div></section>'''+cta('Found a detail <em>you love?</em>','Copy the original post link into your cake brief.'))
root('order.html','Build a WhatsApp inquiry','Prepare a custom cake inquiry and open it in WhatsApp.',intro('From idea to inquiry','Order on <em>WhatsApp.</em>','Bring your date, guest count and design together, then preview the message before opening WhatsApp.')+f'''
<section class="section wrap order-grid"><aside class="order-note"><p class="kicker">How it works</p><h2>One message. All the details.</h2><ol><li><strong>Set the date.</strong> Add the occasion and how many to serve.</li><li><strong>Share your ideas.</strong> A colour, photo, or a cake you love is enough to begin.</li><li><strong>Ask for a quote.</strong> The bakery confirms the price and date in WhatsApp.</li></ol><p>A draft is not a reservation. This demo doesn’t take payments.</p></aside>{form}</section>''')
root('visit.html','Visit in Wellawatte','Find Caked by Amna at 23 Murugan Place, Colombo 06.',intro('Wellawatte · Colombo 06','Find <em>Caked.</em>','The bakery lists its address at 23 Murugan Place, Wellawatte. Confirm collection details directly before travelling.')+f'''
<section class="section wrap split visit"><div><p class="kicker">Address & contact</p><h2>23 Murugan Place.</h2><address>Wellawatte, Colombo 06<br>Sri Lanka</address><p>Instagram lists Monday to Saturday, 9 am to 5 pm. Check with the bakery for holidays or changes.</p><div class="actions">{ext(MAP,'Get Google Maps directions','btn')}{button('order.html','Make an inquiry',True)}</div><p class="muted">The bakery’s Instagram asks customers not to send DMs.</p></div><figure class="map"><iframe src="{MAPFRAME}" title="Google map of Caked by Amna in Wellawatte" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe><figcaption>{ext(MAP,'Open Caked by Amna in Google Maps')}</figcaption></figure></section>''')
