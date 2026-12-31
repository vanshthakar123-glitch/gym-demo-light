"""Generate static pages. No package install required (Python 3.9+)."""
from pathlib import Path
from html import escape

ROOT=Path(__file__).resolve().parents[1]

NAV=[("Home","index.html"),("Training","training.html"),("Coaches","coaches.html"),("Facilities","facilities.html"),("Membership","membership.html"),("Gallery","gallery.html"),("About","about.html")]
PATHS={
"arrow":'<path d="M4 12h15m-6-6 6 6-6 6"/>',
"diagonal":'<path d="M5 19 19 5M7 5h12v12"/>',
"clock":'<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
"check":'<path d="m5 12 4 4L19 6"/>',
"menu":'<path d="M3 7h18M3 12h18M3 17h18"/>',
"close":'<path d="m5 5 14 14M19 5 5 19"/>',
"plus":'<path d="M12 5v14m-7-7h14"/>',
"left":'<path d="m15 18-6-6 6-6"/>',
"right":'<path d="m9 18 6-6-6-6"/>',
"grid":'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
"target":'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
"heart":'<path d="M20.8 8.6c0 4.6-8.8 10.4-8.8 10.4S3.2 13.2 3.2 8.6a4.5 4.5 0 0 1 8.8-1.3 4.5 4.5 0 0 1 8.8 1.3Z"/>',
"zap":'<path d="m13 2-9 12h7l-1 8 10-12h-7l0-8Z"/>',
"people":'<circle cx="9" cy="8" r="3"/><path d="M3 20v-2a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v2m2-16a3 3 0 1 1 0 6m5 10v-2a5 5 0 0 0-4-5"/>'
}
def icon(name,cls=""):
    return f'<svg class="{cls}" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{PATHS[name]}</svg>'
def button(label,href="contact.html",kind="primary",arrow=True):
    return f'<a class="btn btn-{kind}" href="{href}">{label}{icon("diagonal") if arrow else ""}</a>'
def eyebrow(t):return f'<span class="eyebrow"><span class="eyebrow-dot"></span>{t}</span>'
def img(name,alt,loading="lazy",cls="",extra=""):return f'<img class="{cls}" src="assets/images/{name}.webp" alt="{escape(alt)}" loading="{loading}" decoding="async" {extra}>'
def header(active):
    nav=''.join(f'<a href="{href}"'+(' aria-current="page"' if href==active else '')+f'>{label}</a>' for label,href in NAV)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<div class="demo-ribbon"><span>Design concept <b></b> Example gym website</span><span>Light edition / 01</span></div>
<header class="header"><div class="nav-wrap">
<a class="brand" href="index.html" aria-label="Fitness Club home"><img width="43" height="43" src="assets/logo.svg" alt=""><span>fitness<span>club.</span></span></a>
<button id="menu-toggle" class="menu-toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="site-nav">{icon("menu","open-icon")}{icon("close","close-icon")}</button>
<nav id="site-nav" aria-label="Main navigation">{nav}<a class="mobile-cta" href="contact.html">Book a trial {icon("diagonal")}</a></nav>
{button("Book a trial","contact.html","nav")}
</div></header>'''
def footer():
    return f'''<footer class="footer"><div class="footer-inner">
<div class="footer-brand"><a class="brand" href="index.html" aria-label="Fitness Club home"><img width="42" height="42" src="assets/logo.svg" alt=""><span>fitness<span>club.</span></span></a><p>Movement that feels like you. Training, support and a space to build your own rhythm.</p><span class="tag footer-tag">Concept site · Illustrative content</span></div>
<div><h3>Explore</h3><a href="training.html">Training &amp; schedule</a><a href="coaches.html">Coaches</a><a href="facilities.html">Facilities</a><a href="gallery.html">Gallery</a></div>
<div><h3>First steps</h3><a href="membership.html">Membership</a><a href="about.html">About our concept</a><a href="contact.html">Trial experience</a></div>
<div><h3>Example hours</h3><p>Mon–Fri · 6am–10pm<br>Sat–Sun · 7am–8pm</p><p>Sample operating hours only.<br>No physical location represented.</p></div>
</div><div class="footer-bottom"><span>Fitness Club · Fictional gym concept</span><span>Designed for demonstration only. No personal data collected.</span><a href="#top" class="up-link">Back to top ↑</a></div></footer>'''
def page(title,desc,active,body):
    name="Fitness Club" if active=="index.html" else f"{title} | Fitness Club"
    html=f'''<!doctype html><html lang="en" id="top"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f7f8f2"><title>{name}</title><meta name="description" content="{escape(desc)}"><meta name="robots" content="noindex,nofollow"><link rel="icon" href="assets/logo.svg" type="image/svg+xml"><link rel="preload" href="assets/fonts/manrope-bold.ttf" as="font" type="font/ttf" crossorigin><link rel="stylesheet" href="assets/styles.css"><script src="assets/site.js" defer></script></head><body>{header(active)}<main id="main">{body}</main>{footer()}</body></html>'''
    (ROOT/active).write_text(html,encoding="utf-8")
def section_head(tag,title,descr="",cls=""):
    return f'<div class="section-head reveal {cls}"><div>{eyebrow(tag)}<h2>{title}</h2></div>'+ (f'<p>{descr}</p>' if descr else "")+'</div>'
def slim_header(tag,title,desc,art,alt,position=""):
    return f'''<section class="page-hero shell"><div class="page-hero-copy">{eyebrow(tag)}<h1>{title}</h1><p class="lead">{desc}</p><div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>{tag.split(" / ")[-1]}</span></div></div><figure class="page-hero-art {position}">{img(art,alt,"eager",extra='fetchpriority="high"')}<figcaption>Fitness Club / {tag}</figcaption></figure></section>'''
def cta(title="A little stronger starts here.",desc="Take a look around, find a class that fits, and explore what a first session could look like."):
    return f'''<section class="shell cta-wrap reveal"><div class="cta-band"><div>{eyebrow("Your next step")}<h2>{title}</h2><p>{desc}</p></div>{button("Preview a trial","contact.html","dark")}</div></section>'''
def feature(number,title,desc,href,photo,alt):
    return f'''<article class="program-card reveal"><a class="card-image" href="{href}">{img(photo,alt)}<span class="index-pill">{number} / 03</span></a><div class="card-body"><div><h3><a href="{href}">{title}</a></h3><p>{desc}</p></div><a class="round-link" href="{href}" aria-label="Explore {title}">{icon("diagonal")}</a></div></article>'''
home=f'''
<section class="hero shell">
<div class="hero-copy"><span class="hero-kicker"><span class="status-dot"></span> A different kind of gym.</span><h1>Make room<br>for a <em>stronger</em><br>you<span>.</span></h1>
<p class="lead">Find your rhythm in a space designed for every body. Expert-guided workouts, considered facilities, and a community that moves with you.</p>
<div class="hero-actions">{button("Explore a trial","contact.html")}{button("See our training","training.html","outline")}</div>
<div class="hero-foot"><div class="avatar-group">{img("coach-anya","Illustrative strength coach")}{img("coach-dev","Illustrative functional trainer")}{img("coach-maya","Illustrative mobility coach")}</div><div><strong>Good people. Good movement.</strong><span>Get to know our coaching concept.</span></div></div></div>
<div class="hero-art">{img("strength","Athlete training with a dumbbell in a bright modern gym","eager",extra='fetchpriority="high"')}<div class="hero-art-top"><span>MOVE WITH PURPOSE</span><span>THE CLUB</span></div><div class="floating-note">{icon("zap")}<div><strong>Every rep counts.</strong><span>Start with where you are.</span></div></div></div>
</section>
<div class="marquee-bar" aria-label="Our approach: strength, conditioning, mobility, community, consistency"><button class="marquee-toggle" type="button" aria-pressed="false" aria-label="Pause marquee animation" hidden>Ⅱ</button><div class="marquee-track" aria-hidden="true">{(''.join(f'<span>{word}</span><i>✳</i>' for word in ['Strength','Conditioning','Mobility','Community','Consistency'])*3)}</div></div>
<section class="shell section">
{section_head("01 / Find your fit","Train your way.","Three ways to move. One supportive environment. Whatever your starting point, there’s a session for you.")}
<div class="three-grid">
{feature("01","Strength training","Progressive lifts, smart programming, and focused technique.","training.html#strength","strength","Strength training in a bright studio")}
{feature("02","Functional fitness","Train for everyday movement, stamina and confidence.","training.html#functional","coaching","Trainer guiding a member through a movement")}
{feature("03","Mobility &amp; recovery","Make space to stretch, reset and move with ease.","training.html#mobility","studio","Sunlit yoga and movement studio")}
</div><div class="section-link">{button("Explore all training","training.html","outline")}</div></section>
<section class="shell section split-section">
<figure class="split-image reveal">{img("space","Wide open naturally lit fitness club floor")}<figcaption><span class="tag">Designed to move</span><strong>Light. Air. Space.</strong></figcaption></figure>
<div class="split-copy reveal">{eyebrow("02 / Your space")}<h2>A gym that feels <em>good</em> to be in.</h2><p>Thoughtful equipment zones, natural light and room to focus. We believe the best place to train is the one you actually want to come back to.</p><div class="mini-features"><div>{icon("grid")}<span>Purposeful training zones</span></div><div>{icon("heart")}<span>Wellness-first environment</span></div><div>{icon("people")}<span>Space for every experience level</span></div></div>{button("Tour the facilities","facilities.html","outline")}</div>
</section>
<section class="soft-section"><div class="shell section">{section_head("03 / A week in motion","Make time for you.","Explore a sample weekly rhythm of small-group and guided training.")}
<div class="sample-schedule reveal"><div class="schedule-head"><span>MONDAY / SAMPLE</span><a href="training.html#schedule">View full schedule {icon("arrow")}</a></div><div class="schedule-preview"><div><strong>06:30</strong><span>Morning strength</span><span class="tag">Strength</span><a href="contact.html?program=Strength%20training" class="round-link" aria-label="Preview morning strength trial">{icon("diagonal")}</a></div><div><strong>12:00</strong><span>Movement reset</span><span class="tag">Mobility</span><a href="contact.html?program=Mobility%20and%20recovery" class="round-link" aria-label="Preview movement reset trial">{icon("diagonal")}</a></div><div><strong>18:30</strong><span>Functional circuit</span><span class="tag">Functional</span><a href="contact.html?program=Functional%20fitness" class="round-link" aria-label="Preview functional circuit trial">{icon("diagonal")}</a></div></div></div></div></section>
<section class="shell section membership-teaser reveal"><div>{eyebrow("04 / Memberships")}<h2>Find a pace<br>that fits <em>your life.</em></h2><p>Explore example membership options, from independent training to personalised coaching.</p></div><div class="teaser-plan"><span class="tag">Illustrative pricing</span><p>Train your way, from</p><div class="price-display">₹1,499<small>/ month</small></div><a class="text-link" href="membership.html">Compare sample plans {icon("arrow")}</a></div></section>
{cta()}'''
page("Home","A bright, premium fictional fitness club website concept with training, spaces and coaching.", "index.html",home)

programs=[("strength","01","Strength training","Build a base that lasts.","Learn foundational lifts and develop progressive strength with a considered programme. Perfect for first-time lifters and regular gym-goers.","strength","Dumbbell exercise in a sunlit gym",["Technique-focused sessions","Free weights & machines","All experience levels"],"Strength training"),("functional","02","Functional fitness","Move better, every day.","Combine practical movement patterns with conditioning, stability and variety. Develop strength and endurance that carry into life outside the gym.","coaching","Training coach and members practising movement",["Circuit-based workouts","Small-group sessions","Intensity options"],"Functional fitness"),("mobility","03","Mobility & recovery","Leave feeling more like you.","Build control, range and confidence with purposeful movement. An unrushed complement to your strength or conditioning routine.","studio","Light, spacious yoga studio",["Guided mobility sessions","Balance and flexibility","Low-impact movement"],"Mobility and recovery")]
pbody=''
for slug,num,title,head,desc,photo,alt,benefits,program in programs:
    pbody+=f'''<article id="{slug}" class="program-detail reveal {'reverse' if num=='02' else ''}"><div class="detail-media">{img(photo,alt)}<span class="index-pill">{num} / 03</span></div><div>{eyebrow(title)}<h2>{head}</h2><p>{desc}</p><ul class="check-list">{''.join(f'<li>{icon("check")}{x}</li>' for x in benefits)}</ul>{button("Preview this programme","contact.html?program="+program.replace(" ","%20"),"outline")}</div></article>'''
days=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
schedule=[
("Mon","06:30","Morning strength","Strength","45 min","All levels"),
("Mon","12:00","Movement reset","Mobility","35 min","All levels"),
("Mon","18:30","Functional circuit","Functional","45 min","All levels"),
("Tue","07:00","Full-body strength","Strength","50 min","All levels"),
("Tue","17:00","Conditioning lab","Functional","45 min","Moderate"),
("Tue","19:00","Evening mobility","Mobility","40 min","All levels"),
("Wed","06:30","Strength fundamentals","Strength","45 min","Beginner"),
("Wed","12:30","Core & balance","Mobility","35 min","All levels"),
("Wed","18:30","Movement circuit","Functional","45 min","All levels"),
("Thu","07:00","Full-body strength","Strength","50 min","All levels"),
("Thu","17:30","Everyday athlete","Functional","45 min","Moderate"),
("Thu","19:00","Stretch & reset","Mobility","40 min","All levels"),
("Fri","06:30","Strength session","Strength","45 min","All levels"),
("Fri","12:00","Midday mobility","Mobility","35 min","All levels"),
("Fri","18:00","End-of-week circuit","Functional","45 min","All levels"),
("Sat","08:00","Weekend strength","Strength","50 min","All levels"),
("Sat","10:00","Community circuit","Functional","45 min","All levels"),
("Sat","17:00","Slow flow","Mobility","40 min","All levels"),
("Sun","08:30","Morning reset","Mobility","40 min","All levels"),
("Sun","10:00","Foundation lifts","Strength","45 min","Beginner")]
program_lookup={"Strength":"Strength training","Functional":"Functional fitness","Mobility":"Mobility and recovery"}
rows=''.join(f'''<article class="class-row" data-day="{day}" data-type="{cat}" {'hidden' if day!='Mon' else ''}><div class="class-time">{time}</div><div><h3>{name}</h3><p>{length} · {level}</p></div><span class="tag class-tag">{cat}</span><a href="contact.html?program={program_lookup[cat].replace(' ','%20')}&amp;day={day}&amp;time={time}" class="round-link" aria-label="Preview {escape(name)} trial">{icon("diagonal")}</a></article>''' for day,time,name,cat,length,level in schedule)
training=f'''
{slim_header("01 / Training","Find the way<br><em>you like to move.</em>","From your first lift to your daily reset, discover three approaches that fit real life.","coaching","Fitness trainer guiding a gym member")}
<section class="shell section program-list">{pbody}</section>
<section id="schedule" class="soft-section"><div class="shell section">
{section_head("02 / Weekly rhythm","The sample schedule.","Pick a day and a training style to see a typical class schedule. Times are examples, not live bookings.")}
<div class="schedule-controls reveal"><div class="day-tabs" role="group" aria-label="Choose day">{''.join(f'<button type="button" data-day-filter="{d}" aria-pressed="{str(d=="Mon").lower()}">{d}</button>' for d in days)}</div><label class="select-label" for="class-filter">Training style<select id="class-filter"><option value="All">All training</option><option>Strength</option><option>Functional</option><option>Mobility</option></select></label></div>
<div class="class-list reveal" id="class-list">{rows}<p class="empty-state" id="schedule-empty" hidden>No sample sessions in that category. Try another day or training style.</p></div><p class="small-note" id="schedule-result" role="status">Showing 3 Monday sessions.</p>
<noscript><p>JavaScript lets you filter the sample timetable. This Monday example is displayed by default.</p></noscript></div></section>
{cta("The right first step is yours.","Choose a programme and see how a sample trial enquiry could work.")}
'''
page("Training & schedule","Explore strength, functional training and mobility with a sample interactive weekly timetable.","training.html",training)
coach_data=[("coach-anya","Strength & form","Anya","Example strength coach","Progressive strength, beginner confidence, lifting technique.","Illustrative female strength coach standing in a bright gym"),("coach-dev","Functional & endurance","Dev","Example functional coach","Conditioning, practical movement patterns, varied circuits.","Illustrative male functional fitness coach in a white shirt"),("coach-maya","Mobility & movement","Maya","Example mobility coach","Mobility, balance, mindful movement and low-impact sessions.","Illustrative female movement coach in a sunlit studio")]
coaches=f'''
{slim_header("02 / Coaches","Good people.<br><em>Better movement.</em>","A guiding hand can make the difference between showing up and finding your stride. Meet our fictional coaching team.","coaching","Trainer demonstrating an exercise")}
<section class="shell section">{section_head("The team / concept","Support that meets you where you are.","These profiles illustrate how a gym can introduce its own trainers. The people and names are fictional examples.")}
<div class="three-grid coach-grid">
{''.join(f'<article class="coach-card reveal"><div class="coach-photo">{img(photo,alt)}<span class="tag">{tag}</span></div><div class="card-body"><div><h3>{name}</h3><span class="sub-title">{title}</span><p>{desc}</p></div></div></article>' for photo,tag,name,title,desc,alt in coach_data)}
</div></section>
<section class="soft-section"><div class="shell section">{section_head("Our approach","The coach in your corner.")}<div class="values-grid reveal"><article>{icon("target")}<h3>Start with you.</h3><p>We begin with your experience, goals and what feels achievable.</p></article><article>{icon("people")}<h3>Learn, don't guess.</h3><p>Build confidence around technique, equipment and everyday movement.</p></article><article>{icon("heart")}<h3>Build your rhythm.</h3><p>A routine should support your life, not feel like another thing to get through.</p></article></div></div></section>{cta("Get to know the space.","Explore how a guided first visit could look.")}'''
page("Our coaches","Meet the fictional sample coaching team and explore the club's training philosophy.","coaches.html",coaches)

facilities=f'''
{slim_header("03 / Facilities","Room to train.<br><em>Room to breathe.</em>","A calmer, more considered training environment. Take a conceptual tour of the club’s equipment, spaces and movement studio.","space","Modern fitness club with natural light and strength equipment")}
<section class="shell section"><div class="section-head reveal"><div>{eyebrow("01 / Inside the club")}<h2>Purpose in every corner.</h2></div><p>Imagine dedicated spaces that make it easier to get started and stay focused.</p></div>
<div class="spaces-grid"><article class="space-feature reveal">{img("space","Wide gym with strength machines")}<div><span class="tag">01 / Strength floor</span><h3>Space to grow.</h3><p>Free weights, racks and resistance equipment arranged with clear training zones.</p></div></article><article class="space-feature reveal">{img("weights","Neat dumbbells in a light gym")}<div><span class="tag">02 / Equipment</span><h3>Built for the work.</h3><p>From controlled resistance work to everyday strength, equipment that gives you options.</p></div></article><article class="space-feature reveal">{img("studio","Open floor movement studio with mats")}<div><span class="tag">03 / Movement studio</span><h3>Find your flow.</h3><p>Open space for mobility, guided classes and slower, focused sessions.</p></div></article></div>
</section><section class="soft-section"><div class="shell section">{section_head("02 / Equipment concept","Everything has its place.")}<div class="equipment-grid reveal"><article><span>01.</span><h3>Strength</h3><p>Free weights, racks, adjustable benches and resistance machines.</p></article><article><span>02.</span><h3>Conditioning</h3><p>Cardio equipment, functional tools and circuit training space.</p></article><article><span>03.</span><h3>Recovery</h3><p>Floor mats, mobility tools and open movement areas.</p></article><article><span>04.</span><h3>A daily routine</h3><p>Considered circulation, a welcome area and space to prepare.</p></article></div><p class="small-note">Visuals and equipment descriptions are illustrative; no actual gym is represented.</p></div></section>
{cta("See yourself here.","Walk through the experience from the first step in to the last stretch.")}'''
page("Facilities","Explore an illustrative fitness club interior, equipment zones and movement spaces.","facilities.html",facilities)

plans=[("Essentials","Build your own rhythm.","1499","14988",["Independent gym access","Strength & cardio areas","Introductory orientation","Flexible training hours"],False),("Club","A little of everything.","2499","24988",["Everything in Essentials","Sample group classes","Guided floor support","Mobility sessions"],True),("Coached","Make movement personal.","4999","49988",["Everything in Club","Personal coaching sessions","Goal-setting & progress check-ins","Individual training guidance"],False)]
plan_cards=''
for name,desc,monthly,annual,features,featured in plans:
    plan_cards+=f'''<article class="plan-card reveal {'featured' if featured else ''}"><span class="tag">{'Suggested plan' if featured else 'Example membership'}</span><h3>{name}</h3><p>{desc}</p><div class="plan-price"><strong data-month="{monthly}" data-year="{annual}">₹{int(monthly):,}</strong><span data-interval>/ month</span></div><div class="plan-billing" data-billing>Example monthly pricing</div><div class="plan-rule"></div><ul class="check-list">{''.join(f'<li>{icon("check")}{f}</li>' for f in features)}</ul><a class="btn {'btn-dark' if featured else 'btn-outline'} plan-action" href="contact.html?plan={name}&amp;billing=monthly">Preview {name} {icon("diagonal")}</a></article>'''
faqs=[("Is this a real gym membership?","No. This page is part of a fictional website concept. Prices, services and features are examples only. No memberships are sold."),("Can I visit before choosing a plan?","A real gym could offer an introductory visit or trial. The trial page demonstrates an interactive enquiry flow, without sending anything."),("What is the difference between monthly and annual?","The toggle illustrates how a gym might present monthly fees or a discounted annual payment. Neither option creates a real purchase."),("Do I need experience to start?","The concept includes entry-level options for different training styles. Actual gym policies and suitability would depend on the gym."),("Can I switch training styles?","A real gym could provide several programmes depending on membership. This demo shows example options and a sample timetable.")]
membership=f'''
<section class="shell centered-page-hero"><div>{eyebrow("04 / Membership")}<h1>Your goals.<br><em>Your kind of plan.</em></h1><p class="lead">Flexible examples for independent workouts, group training or a more personal approach. All prices shown are illustrative.</p></div></section>
<section class="shell section plans-section"><div class="billing-bar reveal"><div><span class="eyebrow">Compare plans</span><p>Choose a sample billing option.</p></div><div class="segmented" role="group" aria-label="Sample billing interval"><button data-billing-select="monthly" type="button" aria-pressed="true">Monthly</button><button data-billing-select="annual" type="button" aria-pressed="false">Annual <span>Example savings</span></button></div></div><div class="three-grid price-grid">{plan_cards}</div><p id="billing-status" class="small-note" role="status">Showing sample monthly prices. No payment is taken.</p></section>
<section class="soft-section"><div class="shell section faq-layout"><div class="reveal">{eyebrow("Questions & answers")}<h2>Good to <em>know.</em></h2><p>Get the details before choosing your pace.</p></div><div class="faq-list reveal">{''.join(f'<details><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q,a in faqs)}</div></div></section>
{cta("Not sure which way to go?","Preview an introductory session before deciding on a sample membership.")}'''
page("Membership","Compare illustrative gym membership plans and monthly or annual sample prices.","membership.html",membership)

gallery_imgs=[("space","Space","The strength floor","Naturally lit gym floor with modern weight machines"),("strength","Training","Strength in motion","Athlete using a dumbbell in a bright training space"),("studio","Space","A moment to reset","Spacious movement studio with mats and sunlight"),("coaching","Training","With a guiding hand","Sample coach with fitness club members"),("weights","Space","The details matter","Dumbbells and weights arranged in a light gym"),("coach-anya","People","A coach in your corner","Fictional female strength coach"),("coach-dev","People","Move with purpose","Fictional male functional coach"),("coach-maya","People","Find your balance","Fictional mobility coach")]
gallery=f'''
<section class="shell centered-page-hero gallery-hero"><div>{eyebrow("05 / Gallery")}<h1>A place<br><em>in motion.</em></h1><p class="lead">A closer look at our visual concept, from equipment and spaces to the small details that make a gym feel inviting.</p></div></section>
<section class="shell section gallery-section"><div class="filter-bar reveal"><div class="gallery-filters" role="group" aria-label="Gallery filters">{''.join(f'<button type="button" data-gallery-filter="{x}" aria-pressed="{str(x=="All").lower()}">{x}</button>' for x in ["All","Space","Training","People"])}</div><span id="gallery-count" role="status" class="small-note">8 example images</span></div>
<div class="gallery-grid">{''.join(f'<figure class="gallery-card reveal" data-gallery-type="{cat}"><button type="button" data-gallery-open data-img="assets/images/{photo}.webp" data-title="{title}" aria-label="Enlarge {title}">{img(photo,alt)}<span class="gallery-zoom">{icon("diagonal")}</span></button><figcaption><span>{title}</span><span>{cat}</span></figcaption></figure>' for photo,cat,title,alt in gallery_imgs)}</div><p class="small-note">Original concept imagery. The spaces and people are not photographs of a real gym or its staff.</p></section>
<dialog id="gallery-dialog" aria-labelledby="lightbox-title"><div class="lightbox"><div class="lightbox-top"><h2 id="lightbox-title">Gallery</h2><button type="button" id="lightbox-close" class="icon-button" aria-label="Close image">{icon("close")}</button></div><img id="lightbox-image" src="assets/images/space.webp" alt=""><div class="lightbox-controls"><button id="lightbox-prev" class="icon-button" type="button" aria-label="Previous image">{icon("left")}</button><span id="lightbox-count"></span><button id="lightbox-next" class="icon-button" type="button" aria-label="Next image">{icon("right")}</button></div></div></dialog>{cta()}'''
page("Gallery","Browse and enlarge original illustrative gym imagery, training moments, spaces and coaches.","gallery.html",gallery)

about=f'''
{slim_header("06 / About","For all the ways<br><em>you move.</em>","A fitness club concept rooted in a simple idea: training can feel motivating, welcoming and sustainable.","studio","Sunlit spacious movement studio")}
<section class="shell section about-story reveal"><div>{eyebrow("What we believe")}<h2>Progress looks different on everyone.</h2></div><div><p>Fitness isn’t a fixed destination. It’s the little things that happen when you give yourself room to move, learn and try again.</p><p>That's why this concept is built around practical training, thoughtful spaces and coaches who help make movement feel less complicated. From your first session to your next personal milestone, the aim is a routine you can enjoy.</p><p class="small-note">Fitness Club is a generic, fictional design demonstration. This page shows how a gym can communicate its own values and story.</p></div></section>
<section class="soft-section"><div class="shell section">{section_head("A better rhythm","Three simple principles.")}<div class="values-grid reveal"><article>{icon("heart")}<h3>Welcoming.</h3><p>Make training spaces feel approachable for different backgrounds, bodies and experience levels.</p></article><article>{icon("target")}<h3>Purposeful.</h3><p>Use movement that supports your own goals, with clear options and room to learn.</p></article><article>{icon("zap")}<h3>Consistent.</h3><p>Find a routine you want to return to. The small things add up over time.</p></article></div></div></section>
<section class="shell section split-section"><figure class="split-image reveal">{img("coaching","Illustrative fitness coaching in a light studio")}</figure><div class="split-copy reveal">{eyebrow("First steps")}<h2>Start exactly where <em>you are.</em></h2><p>Explore a training style, meet the sample coaches, and see how an introductory session could work.</p>{button("Find your training","training.html","outline")}</div></section>{cta()}'''
page("About","The philosophy and story behind this generic fictional gym website design.","about.html",about)

contact=f'''
<section class="shell contact-hero"><div>{eyebrow("07 / First visit")}<h1>Let’s make<br><em>a first move.</em></h1><p class="lead">Curious about starting? Preview a trial enquiry and see how a prospective member could choose a training style and a visit.</p><div class="demo-notice">{icon("check")}<div><strong>Interactive demo only.</strong><p>Use example details. Nothing is submitted, stored or booked.</p></div></div></div><figure class="contact-art">{img("space","Welcoming naturally lit gym floor","eager")}<figcaption>Find your rhythm.</figcaption></figure></section>
<section class="shell section contact-section"><div class="visit-form-wrap reveal"><div>{eyebrow("Your sample enquiry")}<h2>Plan a trial.</h2><p>Select a few details to preview the enquiry experience.</p></div>
<form id="trial-form" autocomplete="off"><fieldset id="trial-fields" disabled><legend class="sr-only">Sample trial details</legend><div class="form-grid">
<label for="trial-name">First name <span>(sample)</span><input id="trial-name" name="name" placeholder="e.g. Alex" maxlength="40" required></label>
<label for="trial-program">Training interest<select id="trial-program" name="program" required><option value="">Select a training style</option><option>Strength training</option><option>Functional fitness</option><option>Mobility and recovery</option><option>Not sure yet</option></select></label>
<label for="trial-day">Preferred day<select id="trial-day" name="day" required><option value="">Choose a day</option>{''.join(f'<option value="{d}">{full}</option>' for d,full in zip(days,["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]))}</select></label>
<label for="trial-time">Preferred time<select id="trial-time" name="time" required><option value="">Choose a time</option>{''.join(f'<option value="{time}">{time}</option>' for time in sorted({s[1] for s in schedule}|{"09:00","11:00","14:00","16:00"}))}</select></label>
<label for="trial-plan">Membership interest<select id="trial-plan" name="plan"><option value="">Exploring options</option><option>Essentials</option><option>Club</option><option>Coached</option></select></label>
<label for="trial-level">Training experience<select id="trial-level" name="level" required><option value="">Choose one</option><option>Brand new</option><option>Getting back into it</option><option>Training regularly</option></select></label></div>
<label class="checkbox-label"><input type="checkbox" name="confirmed" required><span>I understand this is a fictional demo and no real enquiry will be sent.</span></label>
<button class="btn btn-primary" type="submit">Preview enquiry {icon("diagonal")}</button></fieldset>
<noscript><p class="small-note">Enable JavaScript to preview this demo form.</p></noscript><p class="small-note">No email, phone number or personal information is needed. This form works locally in your browser only.</p></form>
<div id="trial-result" class="form-result" role="status" tabindex="-1" hidden></div></div>
<aside class="visit-aside reveal"><div class="hours-box"><span class="tag">Sample opening hours</span><h3>Time to move.</h3><div><span>Monday – Friday</span><strong>6am – 10pm</strong></div><div><span>Saturday – Sunday</span><strong>7am – 8pm</strong></div><p>Example schedule only. No real location or operating hours.</p></div><div class="aside-card"><h3>What might a first visit include?</h3><ul class="check-list"><li>{icon("check")}An introduction to the training space</li><li>{icon("check")}A chat about your training interests</li><li>{icon("check")}A guided sample exercise experience</li></ul><a class="text-link" href="facilities.html">Explore spaces {icon("arrow")}</a></div></aside>
</section>
<section class="soft-section"><div class="shell section">{section_head("Useful before a visit","A few things to explore.")}<div class="three-grid reveal quick-links"><a href="training.html"><h3>Find a class.</h3><p>Interactive sample schedule</p>{icon("diagonal")}</a><a href="coaches.html"><h3>Meet the team.</h3><p>Illustrative coaching profiles</p>{icon("diagonal")}</a><a href="membership.html"><h3>Compare plans.</h3><p>Sample membership tiers</p>{icon("diagonal")}</a></div></div></section>'''
page("Trial experience","Preview a fictional gym trial enquiry. No data sent, saved, or booked.","contact.html",contact)
print("Generated 8 static pages.")
