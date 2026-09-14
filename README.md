# Colorectal Surgery Sabah — rebuild

A static rebuild of colorectalsurgerysabah.my, redesigned around Datuk Dr. Ratha Krishnan
Sriram's robotic-assisted colorectal surgery training (fellowship in Taiwan & South Korea)
and the da Vinci Surgical System available at Gleneagles Hospital Kota Kinabalu — content
that was real but underplayed on the current site.

Design is intentionally distinct from the dharmaortho.my rebuild: navy-to-cyan gradient
(pulled directly from this clinic's own logo), Space Grotesk + Inter typography, and a
"clinical tech" visual language (thin geometric/precision motifs) instead of a traditional
serif clinic look.

## Structure

- `build.py` — generates every HTML page from structured Python data. **Always re-run this
  after editing content** (`python3 build.py`) — the `.html` files are build output, not
  hand-edited.
- `css/styles.css` — single shared stylesheet (design tokens at the top).
- `js/main.js` — mobile nav toggle, gallery lightbox, booking form submit + confirmation modal.
- `images/` — real assets pulled from the live site: `logo.png` (clinic logo), `dr-ratha.png`
  (doctor portrait, background removed), `clinic-1.jpg`…`clinic-4.jpg` (real clinic photos),
  `favicon.png`.
- Pages: `index.html`, `about.html`, `services.html` (hub), `services/*.html` (4 service
  pages — Colorectal Surgery includes the robotic-surgery flagship section), `gallery.html`,
  `contact.html`, `book-appointment.html`.

## Deploying (GitHub + Netlify, same pattern as your other sites)

1. Push this whole folder to a GitHub repo.
2. In Netlify: "Add new site" → import from GitHub → build command `python3 build.py`,
   publish directory `.` (already set in `netlify.toml`).
3. **Contact form email**: the booking form on `book-appointment.html` uses Netlify Forms
   (`data-netlify="true"`, form name `booking`). After the first deploy, go to
   Netlify → Site configuration → Forms → Form notifications, and add an email notification
   to `enquiry@colorectalsurgerysabah.my` so form submissions land in your inbox.
4. If Netlify's secrets scanner ever flags a false positive (this happened on your other
   sites when an env var name also appears in a committed file) — that's a Netlify build
   setting, not a code problem; uncheck "contains secret values" for that specific variable.

## What's NOT included yet (deferred, same as dharmaortho.my's Phase 1)

- No Supabase CMS / admin dashboard — this is a static-first build so you can review the
  design and content before we add editable content management.
- The Contact page map is a plain Google Maps iframe embed (works fine once deployed live —
  it just can't load inside this sandboxed preview since outbound requests to Google are
  blocked here).
- Gallery currently uses the 4 real clinic-reception/waiting-area photos from the live site.
  The old site's "Clinic Opening" event album (21 photos) wasn't pulled in — say the word if
  you want those added too.
