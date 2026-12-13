# Monetization setup — 40 Days of Python

The course is free. Monetization may support hosting, maintenance, learning materials, and learner support. It must never unlock lessons, change grades, improve certificate eligibility, or provide a paid advantage.

## Current implementation

- Public Python starter guide: `docs/python-starter-guide.html`
- Public learning resources and affiliate disclosure: `docs/resources.html`
- Sponsorship information: `docs/sponsorship.html`
- Advertising and affiliate privacy disclosures: `docs/privacy.html`
- AdSense loader: `docs/ads.js`, intentionally disabled by default.
- AdSense code is only included on public pages. Do not add it to `auth.html` or the authenticated `lessons.html` page.
- No publisher ID, affiliate URL, sponsor, or advertising relationship has been invented or activated.

## Google AdSense activation

1. Create and verify your own AdSense publisher account.
2. Add the website to the AdSense Sites page and wait for Google's site review. The site must be approved before ads can serve.
3. Once Google gives you your publisher ID (format: `ca-pub-XXXXXXXXXXXXXXXX`), edit `docs/ads.js`:
   - Replace the empty `PUBLISHER_ID` with your own ID.
   - Change `ENABLE_AUTO_ADS` from `false` to `true`.
4. Commit and deploy the changes. Check the public site and AdSense account for status.
5. Only add an `ads.txt` file using the exact seller line shown in your own AdSense account. Do not copy a sample publisher ID.
6. Review consent requirements for visitors' locations and configure an appropriate consent solution before serving personalised ads where required.

Google reviews the site and publisher account. Approval and earnings are not guaranteed. The site should offer useful original public content and a good visitor experience. Ads must not be placed in a way that causes accidental clicks or encourages clicks. Never ask learners to click ads.

## Affiliate programme activation

1. Apply to relevant programmes using your own account and read their eligibility, payment, tax, and disclosure terms.
2. Select only products or services that are genuinely useful to Python learners.
3. Add each approved affiliate link to `docs/resources.html` and label it clearly, for example: **Affiliate link — we may earn a commission if you purchase, at no extra cost to you.**
4. Keep a free alternative visible wherever practical. Do not make purchases necessary for course completion.
5. Update the privacy page if the tracking or data practices of the selected programme require more detail.

Never add an affiliate link before the programme approves it. Never disguise affiliate URLs or imply that the project endorses a product that has not been reviewed.

## Sponsorship activation

1. Ask a potential sponsor to contact the project maintainer privately.
2. Agree in writing on the support, duration, deliverables, payment or in-kind value, and any acknowledgement.
3. Review the sponsor and product for suitability for learners.
4. Label sponsor acknowledgements and sponsored content clearly.
5. Do not share learner emails, private account data, or submission details with sponsors.
6. Do not promise grades, certificates, leaderboard placement, or preferential course access.

## Placement and learner protection

- Keep advertising on public information pages only.
- Do not add ads inside the private lessons, authentication, assignment instructions, code samples, grading flow, submission buttons, or certificate workflow.
- Never encourage clicks, impressions, registrations, or purchases through misleading incentives.
- Keep the free course and standard certificate rules unchanged.

## Hosting and domain note

The current site is hosted on a GitHub Pages project URL. AdSense verification and ads.txt handling can depend on the exact hosted-site setup and domain ownership. A custom domain that you control may make long-term publisher verification and root-level ads.txt management easier. Confirm the requirements in your AdSense account before purchasing a domain.
