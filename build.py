#!/usr/bin/env python3
"""
Static site generator for the Colorectal Surgery Sabah rebuild.
Run: python3 build.py
Outputs plain HTML/CSS/JS into the project root (Netlify deploys this as-is).
"""
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))

SITE_NAME = "Colorectal Surgery Sabah"
DOCTOR_NAME = "Datuk Dr. Ratha Krishnan Sriram"
DOCTOR_TITLE = "Consultant Colorectal &amp; General Surgeon"

CONTACT = {
    "address_lines": [
        "Suite 05-08, Level 8, Riverson@Sembulan,",
        "Block A-1, Lorong Riverson@Sembulan,",
        "Off Coastal Highway, 88100 Kota Kinabalu, Sabah",
    ],
    "phone_1": "+6088 518 951",
    "phone_1_href": "+60885518951".replace(" ", ""),
    "whatsapp_display": "+6017 804 0508",
    "whatsapp_href": "https://wa.me/60178040508",
    "email": "enquiry@colorectalsurgerysabah.my",
    "hours": [
        ("Monday – Friday", "9:00 AM – 5:00 PM"),
        ("Saturday", "9:00 AM – 1:00 PM"),
        ("Sunday", "Closed"),
    ],
    "facebook": "https://www.facebook.com/colorectalsurgerysabah",
    "instagram": "https://www.instagram.com/colorectal.surgeon_gleneagles/",
    "youtube": "https://www.youtube.com/@ColorectalSurgerySbhGleneagle",
    "gleneagles_booking": "https://gleneagles.com.my/kota-kinabalu/appointment/colorectal-surgery/ratha-krishnan-sriram",
}

NAV = [
    ("Home", "index.html"),
    ("About Dr", "about.html"),
    ("Services", "services.html"),
    ("Gallery", "gallery.html"),
    ("Contact", "contact.html"),
]

SERVICES = [
    ("Colorectal Surgery", "services/colorectal-surgery.html", "Robotic &amp; laparoscopic colorectal cancer surgery, hemorrhoids, IBD, diverticular disease and more."),
    ("General Surgery", "services/general-surgery.html", "Gallstone disease, thyroid &amp; breast conditions, gastrointestinal disorders, lumps and bumps."),
    ("Endoscopy", "services/endoscopy.html", "OGDS, colonoscopy and colonic stenting for diagnosis, screening and treatment."),
    ("GI Lab", "services/gi-lab.html", "Anorectal manometry, endoanal ultrasonography and biofeedback for pelvic floor disorders."),
]


def base_path(depth):
    return "../" * depth


def page(title, description, body, active, depth=0, extra_head=""):
    bp = base_path(depth)
    nav_links = "\n".join(
        f'<li><a href="{bp}{href}" class="{"active" if active == href else ""}">{label}</a></li>'
        for label, href in NAV
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" type="image/png" href="{bp}images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{bp}css/styles.css">
{extra_head}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner container">
    <a href="{bp}index.html" class="brand">
      <img src="{bp}images/logo.png" alt="{SITE_NAME} logo" class="brand-mark">
      <span class="brand-text">
        <strong>Colorectal Surgery</strong>
        <small>Sabah &middot; Gleneagles Kota Kinabalu</small>
      </span>
    </a>
    <nav class="main-nav" id="main-nav">
      <ul>
        {nav_links}
      </ul>
    </nav>
    <div class="header-cta">
      <a href="{CONTACT['whatsapp_href']}" class="btn btn-ghost" target="_blank" rel="noopener">WhatsApp</a>
      <a href="{bp}book-appointment.html" class="btn btn-primary">Book Consultation</a>
    </div>
    <button class="nav-toggle" id="nav-toggle" aria-label="Toggle menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <img src="{bp}images/logo.png" alt="{SITE_NAME} logo" class="footer-mark">
      <p>{DOCTOR_NAME}<br><span>{DOCTOR_TITLE}</span></p>
      <p class="footer-note">The only Colorectal Surgeon in Sabah, fellowship-trained in robotic &amp; laparoscopic colorectal surgery.</p>
    </div>
    <div class="footer-col">
      <h4>Explore</h4>
      <ul>
        <li><a href="{bp}about.html">About Dr. Ratha</a></li>
        <li><a href="{bp}services.html">Our Services</a></li>
        <li><a href="{bp}gallery.html">Gallery</a></li>
        <li><a href="{bp}book-appointment.html">Book Consultation</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Contact</h4>
      <ul>
        <li>{"<br>".join(CONTACT['address_lines'])}</li>
        <li><a href="tel:{CONTACT['phone_1_href']}">{CONTACT['phone_1']}</a></li>
        <li><a href="{CONTACT['whatsapp_href']}" target="_blank" rel="noopener">WhatsApp: {CONTACT['whatsapp_display']}</a></li>
        <li><a href="mailto:{CONTACT['email']}">{CONTACT['email']}</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Clinic Hours</h4>
      <ul class="hours-list">
        {"".join(f"<li><span>{d}</span><span>{h}</span></li>" for d, h in CONTACT['hours'])}
      </ul>
      <div class="social-row">
        <a href="{CONTACT['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">FB</a>
        <a href="{CONTACT['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">IG</a>
        <a href="{CONTACT['youtube']}" target="_blank" rel="noopener" aria-label="YouTube">YT</a>
      </div>
    </div>
  </div>
  <div class="footer-bottom container">
    <p>&copy; 2026 {SITE_NAME}. All rights reserved.</p>
    <p>Gleneagles Hospital Kota Kinabalu</p>
  </div>
</footer>
<script src="{bp}js/main.js"></script>
</body>
</html>"""


def home_body():
    bp = base_path(0)
    services_cards = "\n".join(
        f"""<a href="{href}" class="service-card">
          <span class="service-index">{i+1:02d}</span>
          <h3>{name}</h3>
          <p>{desc}</p>
          <span class="service-link">Learn more &rarr;</span>
        </a>"""
        for i, (name, href, desc) in enumerate(SERVICES)
    )

    return f"""
<section class="hero">
  <div class="hero-bg-grid" aria-hidden="true"></div>
  <div class="container hero-inner">
    <div class="hero-copy">
      <span class="eyebrow"><span class="dot"></span>Sabah's Only Colorectal Surgeon</span>
      <h1>Robotic-Assisted Precision for Colorectal &amp; General Surgery</h1>
      <p class="hero-sub">{DOCTOR_NAME} is fellowship-trained in laparoscopic and robotic colorectal surgery (Taiwan &amp; South Korea), operating with the da Vinci Surgical System at Gleneagles Hospital Kota Kinabalu &mdash; for smaller incisions, greater precision and faster recovery.</p>
      <div class="hero-actions">
        <a href="book-appointment.html" class="btn btn-primary btn-lg">Book a Consultation</a>
        <a href="{CONTACT['whatsapp_href']}" class="btn btn-outline btn-lg" target="_blank" rel="noopener">Chat on WhatsApp</a>
      </div>
      <div class="hero-badges">
        <span>Board Certified (MOH)</span>
        <span>da Vinci Robotic Surgery</span>
        <span>Former Head, Colorectal Unit &mdash; Hospital Queen Elizabeth</span>
      </div>
    </div>
    <div class="hero-media">
      <div class="hero-media-glow" aria-hidden="true"></div>
      <img src="images/dr-ratha.png" alt="{DOCTOR_NAME}, Consultant Colorectal and General Surgeon" class="hero-photo">
    </div>
  </div>
</section>

<section class="section trust-strip">
  <div class="container trust-grid">
    <div class="trust-item">
      <strong>15+ yrs</strong>
      <span>Surgical experience since 2005</span>
    </div>
    <div class="trust-item">
      <strong>Robotic &amp; Laparoscopic</strong>
      <span>Fellowship training, Taiwan &amp; South Korea</span>
    </div>
    <div class="trust-item">
      <strong>da Vinci System</strong>
      <span>Available at Gleneagles Kota Kinabalu</span>
    </div>
    <div class="trust-item">
      <strong>MS (UKM)</strong>
      <span>Master of Surgery, 2013</span>
    </div>
  </div>
</section>

<section class="section robotic-section">
  <div class="container robotic-grid">
    <div class="robotic-copy">
      <span class="eyebrow eyebrow-dark"><span class="dot"></span>Why Robotic Surgery</span>
      <h2>Enhanced precision, for outcomes that matter</h2>
      <p>The da Vinci Surgical System translates {DOCTOR_NAME.split()[-1] if False else "Dr. Ratha"}'s hand movements into smaller, filtered motions through a 3D high-definition console &mdash; reaching areas of the pelvis that are difficult to access with traditional laparoscopy.</p>
      <ul class="check-list">
        <li>High-definition 3D visualisation of the surgical field</li>
        <li>Tremor-filtered instrument control for finer, more accurate movement</li>
        <li>Smaller incisions than open surgery &mdash; less trauma, less scarring</li>
        <li>Typically shorter hospital stays and faster return to daily life</li>
      </ul>
      <a href="services/colorectal-surgery.html" class="link-arrow">See how it applies to colorectal surgery &rarr;</a>
    </div>
    <div class="robotic-visual" aria-hidden="true">
      <svg viewBox="0 0 400 400" class="robotic-svg">
        <defs>
          <linearGradient id="gradA" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#163C75"/>
            <stop offset="1" stop-color="#25AAE1"/>
          </linearGradient>
        </defs>
        <circle cx="200" cy="200" r="150" fill="none" stroke="url(#gradA)" stroke-width="2" opacity="0.35"/>
        <circle cx="200" cy="200" r="110" fill="none" stroke="url(#gradA)" stroke-width="2" opacity="0.5"/>
        <circle cx="200" cy="200" r="70" fill="url(#gradA)" opacity="0.15"/>
        <g stroke="url(#gradA)" stroke-width="3" stroke-linecap="round">
          <line x1="200" y1="60" x2="200" y2="120"/>
          <line x1="200" y1="280" x2="200" y2="340"/>
          <line x1="60" y1="200" x2="120" y2="200"/>
          <line x1="280" y1="200" x2="340" y2="200"/>
        </g>
        <circle cx="200" cy="200" r="8" fill="url(#gradA)"/>
        <circle cx="200" cy="120" r="5" fill="url(#gradA)"/>
        <circle cx="200" cy="280" r="5" fill="url(#gradA)"/>
        <circle cx="120" cy="200" r="5" fill="url(#gradA)"/>
        <circle cx="280" cy="200" r="5" fill="url(#gradA)"/>
      </svg>
    </div>
  </div>
</section>

<section class="section services-section">
  <div class="container">
    <div class="section-heading">
      <span class="eyebrow eyebrow-dark"><span class="dot"></span>Our Services</span>
      <h2>Comprehensive colorectal &amp; general surgical care</h2>
    </div>
    <div class="services-grid">
      {services_cards}
    </div>
  </div>
</section>

<section class="section about-preview">
  <div class="container about-preview-grid">
    <div class="about-preview-media">
      <img src="images/clinic-1.jpg" alt="Colorectal Surgery Sabah clinic reception at Gleneagles Kota Kinabalu">
    </div>
    <div class="about-preview-copy">
      <span class="eyebrow eyebrow-dark"><span class="dot"></span>About Dr. Ratha</span>
      <h2>A patient-centred approach, backed by advanced training</h2>
      <p>Datuk Dr. Ratha Krishnan Sriram previously served as Head of the Colorectal Surgery Unit at Hospital Queen Elizabeth, Kota Kinabalu, where he built the unit into a centre of excellence. He now practices at Gleneagles Hospital Kota Kinabalu, combining robotic and laparoscopic technique with an emphasis on open communication and trust with every patient.</p>
      <a href="about.html" class="btn btn-outline">Read Full Profile</a>
    </div>
  </div>
</section>

<section class="section cta-banner">
  <div class="container cta-banner-inner">
    <div>
      <h2>Ready to discuss your care?</h2>
      <p>Book a consultation at Gleneagles Kota Kinabalu, or reach out directly via WhatsApp for a quick response.</p>
    </div>
    <div class="cta-actions">
      <a href="book-appointment.html" class="btn btn-primary btn-lg">Book a Consultation</a>
      <a href="contact.html" class="btn btn-ghost-light btn-lg">Contact Us</a>
    </div>
  </div>
</section>
"""


def about_body():
    return f"""
<section class="page-hero page-hero-about">
  <div class="container page-hero-grid">
    <div>
      <span class="eyebrow"><span class="dot"></span>About Dr. Ratha</span>
      <h1>{DOCTOR_NAME}</h1>
      <p class="page-hero-sub">{DOCTOR_TITLE} &mdash; Sabah's only Colorectal Surgeon, fellowship-trained in laparoscopic and robotic colorectal surgery.</p>
    </div>
    <div class="page-hero-photo">
      <img src="images/dr-ratha.png" alt="{DOCTOR_NAME}">
    </div>
  </div>
</section>

<section class="section">
  <div class="container narrow">
    <h2>Professional Overview</h2>
    <p>{DOCTOR_NAME} is widely recognised as the only Colorectal Surgeon in Sabah, offering specialised care across colorectal and general surgery with a patient-centred approach. He previously served as Head of the Colorectal Surgery Unit at Hospital Queen Elizabeth, Kota Kinabalu, where he established the unit as a centre of excellence, before moving to Gleneagles Hospital Kota Kinabalu.</p>

    <h2>Advanced Surgical Training</h2>
    <p>Beyond his core surgical qualifications, Dr. Ratha undertook further fellowship training in advanced laparoscopic and robotic colorectal surgical techniques in Taiwan and South Korea &mdash; keeping his practice aligned with the latest advances in minimally invasive and robotic-assisted surgery. He now performs robotic-assisted colorectal procedures using the da Vinci Surgical System available at Gleneagles Hospital Kota Kinabalu.</p>

    <h2>Philosophy of Care</h2>
    <p>Dr. Ratha prioritises building strong doctor-patient relationships, ensuring open communication and trust throughout every stage of treatment &mdash; from diagnosis and surgical planning through to recovery.</p>

    <div class="timeline">
      <div class="timeline-item">
        <span class="timeline-year">2005</span>
        <div>
          <h3>MBBS &mdash; International Medical University (IMU)</h3>
          <p>Undergraduate medical degree.</p>
        </div>
      </div>
      <div class="timeline-item">
        <span class="timeline-year">2013</span>
        <div>
          <h3>MS (Master of Surgery) &mdash; Universiti Kebangsaan Malaysia (UKM)</h3>
          <p>Residency training at Hospital Universiti Kebangsaan Malaysia and Hospital Tuanku Ja'afar, Seremban.</p>
        </div>
      </div>
      <div class="timeline-item">
        <span class="timeline-year">&mdash;</span>
        <div>
          <h3>Board Certified Colorectal Surgeon (MOH)</h3>
          <p>Recognised specialist certification with the Ministry of Health Malaysia.</p>
        </div>
      </div>
      <div class="timeline-item timeline-highlight">
        <span class="timeline-year">&mdash;</span>
        <div>
          <h3>Fellowship in Laparoscopic &amp; Robotic Colorectal Surgery</h3>
          <p>Advanced overseas training in Taiwan and South Korea in minimally invasive and robotic-assisted colorectal surgical techniques.</p>
        </div>
      </div>
      <div class="timeline-item">
        <span class="timeline-year">&mdash;</span>
        <div>
          <h3>Head, Colorectal Surgery Unit &mdash; Hospital Queen Elizabeth, Kota Kinabalu</h3>
          <p>Built and led the unit as a centre of excellence for colorectal care in Sabah.</p>
        </div>
      </div>
    </div>

    <h2>Languages</h2>
    <p>English, Malay, Tamil</p>

    <div class="inline-cta">
      <a href="book-appointment.html" class="btn btn-primary">Book a Consultation</a>
      <a href="services.html" class="btn btn-outline">View Our Services</a>
    </div>
  </div>
</section>
"""


def services_hub_body():
    cards = "\n".join(
        f"""<a href="{href}" class="service-card service-card-lg">
          <span class="service-index">{i+1:02d}</span>
          <h3>{name}</h3>
          <p>{desc}</p>
          <span class="service-link">Learn more &rarr;</span>
        </a>"""
        for i, (name, href, desc) in enumerate(SERVICES)
    )
    return f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow"><span class="dot"></span>Our Services</span>
    <h1>Comprehensive Colorectal &amp; General Surgical Care</h1>
    <p class="page-hero-sub">From robotic-assisted colorectal surgery to endoscopy and pelvic floor diagnostics &mdash; care built around individualised treatment planning.</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="services-grid services-grid-hub">
      {cards}
    </div>
  </div>
</section>
"""


SERVICE_PAGES = {
    "colorectal-surgery": {
        "name": "Colorectal Surgery",
        "intro": "Specialised surgical and non-surgical management of conditions affecting the colon, rectum and anus &mdash; including colorectal cancer, using robotic-assisted and laparoscopic techniques for better precision and faster recovery.",
        "robotic": True,
        "conditions": [
            ("Colorectal Cancer &amp; Cancer Screening", "Early detection through colonoscopy screening, and individualised surgical treatment planning including robotic-assisted resection where appropriate."),
            ("Diverticular Disease", "Management of diverticulosis and diverticulitis, from conservative treatment through to surgery for complicated cases."),
            ("Hemorrhoids &amp; Anal Fissure", "Both non-surgical and surgical treatment options tailored to severity."),
            ("Anal Fistula", "Assessment and surgical management of fistula tracts."),
            ("Inflammatory Bowel Disease", "Ongoing management of Crohn's disease and ulcerative colitis, medical and surgical."),
            ("Constipation &amp; Pelvic Floor Disorders", "Diagnosis via the GI Lab, with individualised treatment plans."),
            ("Cytoreductive Surgery with HIPEC", "Specialised surgical treatment for advanced abdominal cancers."),
        ],
    },
    "general-surgery": {
        "name": "General Surgery",
        "intro": "A broad range of surgical and non-surgical care for conditions affecting the abdomen and beyond, combining surgical treatment with medication management, wound care, stoma management and incontinence treatment.",
        "robotic": False,
        "conditions": [
            ("Gallstone Disease", "Diagnosis and treatment of gallstones, including cholecystectomy (surgical gallbladder removal)."),
            ("Thyroid Conditions", "Management of hyperthyroidism, hypothyroidism and thyroid cancer, including thyroidectomy where indicated."),
            ("Breast Diseases", "Assessment of benign and malignant breast conditions, from lumpectomy to mastectomy."),
            ("Gastrointestinal Disorders", "Conditions affecting the esophagus, stomach, intestines, liver, gallbladder and pancreas."),
            ("Lumps &amp; Bumps", "Assessment and removal of benign or malignant growths, including skin lesions and tumours."),
        ],
    },
    "endoscopy": {
        "name": "Endoscopy",
        "intro": "Diagnostic and therapeutic endoscopic procedures performed under sedation or anaesthesia for patient comfort.",
        "robotic": False,
        "conditions": [
            ("OGDS (Oesophago-gastro-duodenoscopy)", "Examines the esophagus, stomach and duodenum to diagnose and treat acid reflux, ulcers and GI bleeding."),
            ("Colonoscopy", "Evaluates the large intestine &mdash; used for colon cancer screening and to diagnose and treat inflammatory bowel disease, polyps and gastrointestinal bleeding."),
            ("Colonic Stenting", "Places a stent to relieve a colonic obstruction, either as a bridge to surgery or for palliative care."),
        ],
    },
    "gi-lab": {
        "name": "GI Lab",
        "intro": "Specialised diagnostic and non-invasive treatment services for pelvic floor and anorectal function, using advanced diagnostic technology.",
        "robotic": False,
        "conditions": [
            ("Anorectal Manometry", "Evaluates rectal and anal sphincter muscle function to help diagnose fecal incontinence, chronic constipation and pelvic floor dysfunction."),
            ("Endoanal Ultrasonography", "High-frequency ultrasound imaging of the anal canal to identify anal fistulas, abscesses and sphincter injuries."),
            ("Biofeedback", "A non-invasive treatment for pelvic floor disorders, using real-time muscle activity feedback to strengthen pelvic floor musculature."),
        ],
    },
}


def service_body(slug):
    data = SERVICE_PAGES[slug]
    conditions_html = "\n".join(
        f"""<div class="condition-card"><h3>{title}</h3><p>{desc}</p></div>"""
        for title, desc in data["conditions"]
    )
    robotic_block = ""
    if data["robotic"]:
        robotic_block = """
<section class="section robotic-callout">
  <div class="container robotic-grid">
    <div class="robotic-visual" aria-hidden="true">
      <svg viewBox="0 0 400 400" class="robotic-svg">
        <defs>
          <linearGradient id="gradB" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#163C75"/>
            <stop offset="1" stop-color="#25AAE1"/>
          </linearGradient>
        </defs>
        <circle cx="200" cy="200" r="150" fill="none" stroke="url(#gradB)" stroke-width="2" opacity="0.35"/>
        <circle cx="200" cy="200" r="110" fill="none" stroke="url(#gradB)" stroke-width="2" opacity="0.5"/>
        <circle cx="200" cy="200" r="70" fill="url(#gradB)" opacity="0.15"/>
        <g stroke="url(#gradB)" stroke-width="3" stroke-linecap="round">
          <line x1="200" y1="60" x2="200" y2="120"/>
          <line x1="200" y1="280" x2="200" y2="340"/>
          <line x1="60" y1="200" x2="120" y2="200"/>
          <line x1="280" y1="200" x2="340" y2="200"/>
        </g>
        <circle cx="200" cy="200" r="8" fill="url(#gradB)"/>
        <circle cx="200" cy="120" r="5" fill="url(#gradB)"/>
        <circle cx="200" cy="280" r="5" fill="url(#gradB)"/>
        <circle cx="120" cy="200" r="5" fill="url(#gradB)"/>
        <circle cx="280" cy="200" r="5" fill="url(#gradB)"/>
      </svg>
    </div>
    <div class="robotic-copy">
      <span class="eyebrow eyebrow-dark"><span class="dot"></span>Robotic-Assisted Colorectal Surgery</span>
      <h2>Da Vinci precision, where it matters most</h2>
      <p>For eligible colorectal cases &mdash; including colorectal cancer and rectal prolapse &mdash; Dr. Ratha offers robotic-assisted surgery using the da Vinci Surgical System at Gleneagles Hospital Kota Kinabalu, drawing on his fellowship training in Taiwan and South Korea.</p>
      <ul class="check-list">
        <li>High-definition 3D visualisation for clearer anatomical views</li>
        <li>Tremor-filtered robotic arms for precise movement in the pelvis</li>
        <li>Smaller incisions, less trauma and scarring than open surgery</li>
        <li>Individualised treatment planning &mdash; robotic, laparoscopic or open, based on your case</li>
      </ul>
    </div>
  </div>
</section>
"""
    return f"""
<section class="page-hero page-hero-service">
  <div class="container">
    <span class="eyebrow"><span class="dot"></span>Our Services</span>
    <h1>{data['name']}</h1>
    <p class="page-hero-sub">{data['intro']}</p>
  </div>
</section>
{robotic_block}
<section class="section">
  <div class="container">
    <h2>Conditions We Treat</h2>
    <div class="conditions-grid">
      {conditions_html}
    </div>
    <div class="inline-cta">
      <a href="../book-appointment.html" class="btn btn-primary">Book a Consultation</a>
      <a href="../services.html" class="btn btn-outline">All Services</a>
    </div>
  </div>
</section>
"""


def gallery_body():
    photos = [
        ("images/clinic-1.jpg", "Clinic reception, Colorectal Surgery Sabah @ Gleneagles Kota Kinabalu"),
        ("images/clinic-2.jpg", "Clinic reception area"),
        ("images/clinic-3.jpg", "Clinic reception, view two"),
        ("images/clinic-4.jpg", "Patient waiting area"),
    ]
    grid = "\n".join(
        f"""<button class="gallery-item" data-src="{src}" data-caption="{cap}">
          <img src="{src}" alt="{cap}" loading="lazy">
        </button>"""
        for src, cap in photos
    )
    return f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow"><span class="dot"></span>Gallery</span>
    <h1>Inside the Clinic</h1>
    <p class="page-hero-sub">A look at Colorectal Surgery Sabah's clinic at Gleneagles Hospital Kota Kinabalu.</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="gallery-grid">
      {grid}
    </div>
  </div>
</section>
<div class="lightbox" id="lightbox" hidden>
  <button class="lightbox-close" id="lightbox-close" aria-label="Close">&times;</button>
  <img src="" alt="" id="lightbox-img">
  <p id="lightbox-caption"></p>
</div>
"""


def contact_body():
    return f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow"><span class="dot"></span>Contact Us</span>
    <h1>Get in Touch</h1>
    <p class="page-hero-sub">We're happy to answer questions about your care, or help you book a consultation.</p>
  </div>
</section>
<section class="section">
  <div class="container contact-grid">
    <div class="contact-card">
      <h3>Clinic Address</h3>
      <p>{"<br>".join(CONTACT['address_lines'])}</p>
      <h3>Phone</h3>
      <p><a href="tel:{CONTACT['phone_1_href']}">{CONTACT['phone_1']}</a></p>
      <h3>WhatsApp</h3>
      <p><a href="{CONTACT['whatsapp_href']}" target="_blank" rel="noopener">{CONTACT['whatsapp_display']}</a></p>
      <h3>Email</h3>
      <p><a href="mailto:{CONTACT['email']}">{CONTACT['email']}</a></p>
      <h3>Clinic Hours</h3>
      <ul class="hours-list hours-list-light">
        {"".join(f"<li><span>{d}</span><span>{h}</span></li>" for d, h in CONTACT['hours'])}
      </ul>
    </div>
    <div class="contact-map">
      <iframe
        title="Gleneagles Hospital Kota Kinabalu location"
        src="https://www.google.com/maps?q=Gleneagles+Hospital+Kota+Kinabalu&output=embed"
        loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      <div class="inline-cta">
        <a href="book-appointment.html" class="btn btn-primary">Book a Consultation</a>
      </div>
    </div>
  </div>
</section>
"""


def booking_body():
    hours_html = "".join(f"<li><span>{d}</span><span>{h}</span></li>" for d, h in CONTACT['hours'])
    return f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow"><span class="dot"></span>Book a Consultation</span>
    <h1>Request an Appointment</h1>
    <p class="page-hero-sub">Choose whichever is easiest for you &mdash; message us directly on WhatsApp, or book straight into the clinic schedule through Gleneagles' own portal. For urgent matters, please call or WhatsApp us directly.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="booking-options">
      <div class="booking-option-card">
        <div class="booking-option-icon" aria-hidden="true">
          <svg viewBox="0 0 48 48">
            <defs>
              <linearGradient id="gradW" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0" stop-color="#163C75"/>
                <stop offset="1" stop-color="#25AAE1"/>
              </linearGradient>
            </defs>
            <circle cx="24" cy="24" r="22" fill="url(#gradW)" opacity="0.12"/>
            <path fill="url(#gradW)" d="M24 8c-9.4 0-17 7.6-17 17 0 3 .8 5.9 2.3 8.4L7 41l7.9-2.1c2.4 1.3 5.1 2 7.9 2h.1c9.4 0 17-7.6 17-17S33.3 8 24 8zm0 31.1h-.1c-2.5 0-4.9-.7-7-1.9l-.5-.3-4.7 1.2 1.3-4.6-.3-.5A13.8 13.8 0 0 1 10.9 25C10.9 17 17.3 10.7 24 10.7S37.1 17 37.1 25 30.7 39.1 24 39.1zm7.6-9.9c-.4-.2-2.5-1.2-2.9-1.4-.4-.1-.6-.2-.9.2s-1 1.4-1.3 1.6c-.2.2-.5.3-.9.1-.4-.2-1.8-.7-3.4-2.1-1.3-1.1-2.1-2.5-2.3-2.9-.2-.4 0-.6.2-.8.2-.2.4-.5.6-.7.2-.2.3-.4.4-.6.1-.3.1-.5 0-.7-.1-.2-.9-2.1-1.2-2.9-.3-.8-.6-.6-.9-.6h-.7c-.3 0-.7.1-1 .5-.4.4-1.4 1.3-1.4 3.2s1.4 3.8 1.6 4c.2.3 2.8 4.3 6.8 6 1 .4 1.7.6 2.3.8.9.3 1.8.2 2.4.1.7-.1 2.5-1 2.8-2 .4-1 .4-1.8.3-2-.1-.2-.4-.3-.8-.5z"/>
          </svg>
        </div>
        <h3>Chat on WhatsApp</h3>
        <p>Message our team directly with your concern and a few preferred dates &mdash; the fastest way to reach us, especially for quick questions or urgent scheduling.</p>
        <a href="{CONTACT['whatsapp_href']}" class="btn btn-primary btn-lg" target="_blank" rel="noopener">Chat on WhatsApp</a>
      </div>
      <div class="booking-option-card">
        <div class="booking-option-icon" aria-hidden="true">
          <svg viewBox="0 0 48 48">
            <defs>
              <linearGradient id="gradG" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0" stop-color="#163C75"/>
                <stop offset="1" stop-color="#25AAE1"/>
              </linearGradient>
            </defs>
            <circle cx="24" cy="24" r="22" fill="url(#gradG)" opacity="0.12"/>
            <rect x="10" y="12" width="28" height="26" rx="2.5" fill="none" stroke="url(#gradG)" stroke-width="2.4"/>
            <line x1="10" y1="19" x2="38" y2="19" stroke="url(#gradG)" stroke-width="2.4"/>
            <line x1="16" y1="8" x2="16" y2="15" stroke="url(#gradG)" stroke-width="2.4" stroke-linecap="round"/>
            <line x1="32" y1="8" x2="32" y2="15" stroke="url(#gradG)" stroke-width="2.4" stroke-linecap="round"/>
            <path d="M24 24v9M19.5 28.5h9" stroke="url(#gradG)" stroke-width="2.6" stroke-linecap="round"/>
          </svg>
        </div>
        <h3>Book via Gleneagles Portal</h3>
        <p>Pick a date and time straight into Dr. Ratha's clinic schedule at Gleneagles Hospital Kota Kinabalu through their official online appointment system.</p>
        <a href="{CONTACT['gleneagles_booking']}" class="btn btn-outline btn-lg" target="_blank" rel="noopener">Book via Gleneagles Portal</a>
      </div>
    </div>
  </div>
</section>

<section class="section booking-steps-section">
  <div class="container">
    <div class="section-heading">
      <span class="eyebrow eyebrow-dark"><span class="dot"></span>What Happens Next</span>
      <h2>Simple, three-step scheduling</h2>
    </div>
    <div class="booking-steps">
      <div class="booking-step">
        <span class="booking-step-num">1</span>
        <h3>Reach out</h3>
        <p>Message us on WhatsApp or pick a slot on the Gleneagles portal &mdash; whichever is easier for you.</p>
      </div>
      <div class="booking-step">
        <span class="booking-step-num">2</span>
        <h3>Share a few details</h3>
        <p>Let us know your concern and preferred dates so we can match you with the right appointment type.</p>
      </div>
      <div class="booking-step">
        <span class="booking-step-num">3</span>
        <h3>Get confirmed</h3>
        <p>Our team confirms your appointment time at Gleneagles Hospital Kota Kinabalu by WhatsApp or phone.</p>
      </div>
    </div>
  </div>
</section>

<section class="section booking-contact-section">
  <div class="container">
    <div class="contact-card booking-quick-contact">
      <div class="booking-quick-contact-col">
        <h3>Prefer to call?</h3>
        <p><a href="tel:{CONTACT['phone_1_href']}">{CONTACT['phone_1']}</a> &middot; <a href="{CONTACT['whatsapp_href']}" target="_blank" rel="noopener">{CONTACT['whatsapp_display']}</a></p>
      </div>
      <div class="booking-quick-contact-col">
        <h3>Clinic Hours</h3>
        <ul class="hours-list hours-list-light">
          {hours_html}
        </ul>
      </div>
    </div>
  </div>
</section>
"""


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)


def main():
    write(
        "index.html",
        page(
            title=f"{SITE_NAME} @ Gleneagles | Kota Kinabalu — {DOCTOR_NAME}",
            description="Robotic-assisted colorectal and general surgery in Kota Kinabalu with Datuk Dr. Ratha Krishnan Sriram, Sabah's only Colorectal Surgeon, at Gleneagles Hospital Kota Kinabalu.",
            body=home_body(),
            active="index.html",
            depth=0,
        ),
    )

    write(
        "about.html",
        page(
            title=f"About {DOCTOR_NAME} | {SITE_NAME}",
            description="Profile, qualifications and robotic surgery fellowship training of Datuk Dr. Ratha Krishnan Sriram, Consultant Colorectal & General Surgeon at Gleneagles Kota Kinabalu.",
            body=about_body(),
            active="about.html",
            depth=0,
        ),
    )

    write(
        "services.html",
        page(
            title=f"Our Services | {SITE_NAME}",
            description="Colorectal surgery, general surgery, endoscopy and GI Lab services offered by Datuk Dr. Ratha Krishnan Sriram at Gleneagles Kota Kinabalu.",
            body=services_hub_body(),
            active="services.html",
            depth=0,
        ),
    )

    for slug, data in SERVICE_PAGES.items():
        write(
            f"services/{slug}.html",
            page(
                title=f"{data['name']} | {SITE_NAME}",
                description=data["intro"].replace("&mdash;", "-").replace("&amp;", "&"),
                body=service_body(slug),
                active="services.html",
                depth=1,
            ),
        )

    write(
        "gallery.html",
        page(
            title=f"Gallery | {SITE_NAME}",
            description="Photos from the Colorectal Surgery Sabah clinic at Gleneagles Hospital Kota Kinabalu.",
            body=gallery_body(),
            active="gallery.html",
            depth=0,
        ),
    )

    write(
        "contact.html",
        page(
            title=f"Contact Us | {SITE_NAME}",
            description="Contact Colorectal Surgery Sabah at Gleneagles Hospital Kota Kinabalu — address, phone, WhatsApp and clinic hours.",
            body=contact_body(),
            active="contact.html",
            depth=0,
        ),
    )

    write(
        "book-appointment.html",
        page(
            title=f"Book a Consultation | {SITE_NAME}",
            description="Request a consultation appointment with Datuk Dr. Ratha Krishnan Sriram at Gleneagles Hospital Kota Kinabalu.",
            body=booking_body(),
            active="",
            depth=0,
        ),
    )

    # static assets
    for fname in ("logo.png", "dr-ratha.png", "clinic-1.jpg", "clinic-2.jpg", "clinic-3.jpg", "clinic-4.jpg", "favicon.png"):
        pass  # already in place under images/


if __name__ == "__main__":
    main()
