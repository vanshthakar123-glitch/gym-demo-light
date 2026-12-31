# Fitness Club – Light Edition

A reusable, **fictional** gym website design demo with a bright visual identity, sage accents, original illustrative photography, eight standalone HTML pages and client-side interactions.

## Preview

No installation, packages, API key, database or build step is needed. Open `index.html`, or serve the directory with:

```sh
python3 -m http.server 8080
```

Open http://localhost:8080. The site's relative links and bundled assets work on static hosts. No environment variables are required.

## Pages

- **Home:** editorial hero, training types, facility introduction, schedule and membership previews.
- **Training:** programme details and an interactive seven-day sample timetable with day/category filtering and trial links.
- **Coaches:** fictional profile examples.
- **Facilities:** illustrative equipment and movement spaces.
- **Membership:** sample monthly/annual pricing, plan selection and FAQ.
- **Gallery:** filters, accessible enlarged photo dialog and keyboard controls.
- **About:** example fitness-club values.
- **Trial:** local, validated sample enquiry preview with programme/plan prefill.

## Data, accessibility and assets

This is a generic concept, not a live gym or actual booking/commerce site. The example gym, people, membership prices, schedules and imagery are fictional illustrations; no reviews, qualifications, location, or contact details are misrepresented. The trial form does not transmit or persist any data. No third-party scripts, trackers, or remote assets are loaded. Animations can be reduced via system preferences and the homepage ticker can be paused.

All photos are original AI-generated visual concepts, then cropped and optimized into local WebP assets. Manrope and Fraunces are bundled under the SIL Open Font License; see `assets/fonts/OFL-*.txt`. The original favicon/wordmark is an inline/vector design.

## Editing

Edit static HTML, shared `assets/styles.css` and `assets/site.js`. The original markup generator is in `tools/build.py`; run this script from any directory with Python 3.9+ to regenerate all eight pages. Keep changes in the generator if you plan to regenerate.

## Hosting

The repository is already static. No build command is needed. Demo use for prospective clients should use a hosting plan that permits the intended use. Do not collect real prospective-member details through this demo.
