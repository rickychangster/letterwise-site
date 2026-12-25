# letterwise-site

The home page for [Letterwise](https://github.com/rickychangster/letterwise), served by GitHub Pages at
**https://letterwise.rickychang.com/**.

A single static page: `index.html` (no build step, no analytics, no third-party requests). Fonts are
Lexend Deca (SIL Open Font License, see `fonts/OFL-lexend-deca.txt`), self-hosted. Screenshots come from the
iPhone app's App Store set and the Android app's Play graphics (`play/graphics` on the private repo's
`android` branch), all made from sample data, never real data.

To change the App Store button once the app is live, replace the "Coming soon" `span.btn.soon` in the hero
and the iPhone card with the App Store link, and add
`<meta name="apple-itunes-app" content="app-id=6851325331">` to the head.

© 2026 Ricky Chang. Page text and images: all rights reserved. Code: MIT.

## Android closed beta

Open since Dec 2026: testers join https://groups.google.com/g/letterwise-testers, then opt in at
https://play.google.com/apps/testing/com.rickychang.letterwise. When Letterwise goes public on Google Play,
replace the `#android-test` section with the Play Store link, and the hero's "Coming soon to Google Play" with it.
(`.step-link` without an href still renders as "opening soon", for any future beta.)
