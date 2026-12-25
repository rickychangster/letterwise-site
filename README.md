# letterwise-site

The home page for [Letterwise](https://github.com/rickychangster/letterwise), served by GitHub Pages at
**https://letterwise.rickychang.com/**.

A single static page: `index.html` (no build step, no analytics, no third-party requests). Fonts are
Lexend Deca (SIL Open Font License, see `fonts/OFL-lexend-deca.txt`), self-hosted. Screenshots come from the
iPhone app's App Store set (made from sample data, never real data).

To change the App Store button once the app is live, replace the "Coming soon" `span.btn.soon` in the hero
and the iPhone card with the App Store link, and add
`<meta name="apple-itunes-app" content="app-id=6851325331">` to the head.

© 2026 Ricky Chang. Page text and images: all rights reserved. Code: MIT.

## When the Android closed beta opens

Google Play only activates the join links after it approves the closed test. Then, in `index.html`:
1. In the `#android-test` section, add `href="https://groups.google.com/g/letterwise-testers"` to the
   "Join the group" link and `href="https://play.google.com/apps/testing/com.rickychang.letterwise"` to the
   "Opt in on Google Play" link (both are marked with an HTML comment). Links without an href show as
   "opening soon".
2. Remove the `p.soon-note` paragraph, and change "Beta opening soon" on the Android card to "Beta open".
