# Zərf • reveal checkpoint
Base and rollback c246bd77c897ed485fef4923c24bcdb2b29fc9f8. Preserve original home, order, every legacy gift and both earlier rejected experiments separately. Do not deploy this note.
1. Review actual 26 screens. Prioritize depth and recipient control in Buket and Ad günü. Preserve Hekayə's editorial pacing.
2. Check the static entry contracts before implementation. Never patch minified bundles. Preserve names, editor notes, sample status and language.
3. Verify rendered scenes, user control, skip, keyboard, low motion, fallbacks, order and links before any narrow production change. No customer data.

## Review gate | c4fb916

- Reviewed all 26 mobile renders and reused the earlier three-language route inventory. Priority 1 is Buket for a tactile shared ritual and short personal memories. Priority 2 is Ad günü for making a wish together, even without the microphone. Hekayə remains the third lead for photos and milestones. Keep the six mood letters in Açanda available through filters. The other 22 are occasional or style-led choices with no evidence for removal. No change to the hero, featured shelf, filters, gift URLs, pricing, auth, order or music.
- Direction from [Hermès gifting](https://www.hermes.com/us/en/faq/online-shopping/gifting/) and [Bruno Simon](https://bruno-simon.com/) — let wrapping set up the object and teach the first action through the object. No third-party art or code. Layered Blender Cycles renders, local WebP, native user activation, no extra WebGL context or new audio. CSS timing 2.2–3.6 s, interrupted by activation. Seven flower actions and the existing birthday ritual set the remaining pace. No timed lock.
- Production scope is two sample entry HTML files and reveal/ only. Models and checks belong on this branch. This checkout has no authoring project for the underlying runtime. Regenerate the hook as part of the public sample build upstream. Keep the separate protected document path unchanged. A valid personal issuance and cross-device receipt require the owner's test environment. Do not claim parity with paid delivery based on a public demo.
- Fixture Zərf name Leyla with invented notes. No external sends. Both edited previews through order review in AZ WebKit at 390, RU Chromium at 390 and desktop, EN Chromium at 360 with keyboard and reduced motion. The native birthday message appears before the photo slideshow, so check immediately. A fixed delayed check missed it on the original too. Root auto-selects English in en-US. Test the AZ home in az-AZ and all explicit QR fragments in en-US. WebKit logs an existing ignored interactive-widget viewport directive. Real phones, Safari, physical scan, audio quality, microphone and screen reader not verified. Automated axe limited to the two opening panels.
- The feature is progressive. Missing art leaves the original CTA usable. Repeat after upstream changes. The next priority is a hold/replay control for the personal note in the actual source, and then testing occasion-first discovery with the current three leads.

Run from the repository root with Python Playwright, Chromium and Playwright WebKit, keeping generated screenshots outside the release tree. Set WEBKIT_PATH only for a custom installation. Set the axe-core local file at /tmp/axe.js for keys.py.
```
python -m http.server 3760 --bind 127.0.0.1
# second shell
python review/routes.py http://127.0.0.1:3760
python review/keys.py http://127.0.0.1:3760
python review/smoke.py http://127.0.0.1:3760
python review/verify.py chromium http://127.0.0.1:3760 both,ru,390,844,home,n,2 both,en,360,740,key,r,1 both,ru,1440,900,home,n,1 buket,ru,360,740,slow,r,1 buket,en,390,844,failure,r,1
python review/verify.py webkit http://127.0.0.1:3760 both,az,390,844,home,n,1 both,en,360,740,check,r,2 both,ru,1440,900,check,r,1
# Baseline with a detached c246bd7 worktree served on port 3820
python review/verify.py chromium http://127.0.0.1:3820 both,ru,390,844,home,n,2
```
