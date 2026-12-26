# letterwise-site

The home page for [Letterwise](https://github.com/rickychangster/letterwise), served by GitHub Pages at
**https://letterwise.rickychang.com/**.

Static pages (no build step, no analytics, no third-party requests): `index.html`, plus `support.html` and
`privacy.html`. Those two are made from the core repo's `src/pages/` text, the same text as the copies on
rickychangster.github.io/letterwise/ that the apps open, so edit it there and run `python3 scripts/pages.py ../core`. Fonts are
Lexend Deca (SIL Open Font License, see `fonts/OFL-lexend-deca.txt`), self-hosted. Screenshots come from the
iPhone app's App Store set and the Android app's Play graphics (`play/graphics` on the private repo's
`android` branch), all made from sample data, never real data.

Letterwise is on the App Store (https://apps.apple.com/app/letterwise-spelling-recall/id6851325331); the page links it
from the hero and the iPhone card, and the head's `apple-itunes-app` meta shows Safari's Smart App Banner.

© 2026 Ricky Chang. Page text and images: all rights reserved. Code: MIT.

## Android closed beta

Open since Dec 2026: testers join https://groups.google.com/g/letterwise-testers, then opt in at
https://play.google.com/apps/testing/com.rickychang.letterwise. When Letterwise goes public on Google Play,
replace the `#android-test` section with the Play Store link, and the hero's "Coming soon to Google Play" with it.
(`.step-link` without an href still renders as "opening soon", for any future beta.)
