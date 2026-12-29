# Buket • private test only

Branch prototype/buket-letter is based on c246bd77c897ed485fef4923c24bcdb2b29fc9f8. Do not merge or deploy this directory. Existing homepage, checkout, gift pages and older experiments stay untouched.

Baseline from integration/night-review 8dfe350. The original public demonstration tag originally used the browser language. The corrected tag encodes https://zerf.store/numune/buket/#dil=az and opens the example for Nərgiz, with a sample badge and a sales link. It is not a customer gift. The older owner-only address requires sign-in.

Fresh catalogue run in /workspace/scratch/buket collected 26 distinct homepage links, 26 public HTTP 200 responses and mobile 390×844 covers and reveals. Hypothesis for Buket: a named envelope and one deliberate opening can get the recipient to a specific memory sooner. Test only fictional material. Compare against the same recipient and words in the current editor. Preserve the public route separately. No proof of demand, print reliability or personal delivery.

## Implementation

The prototype is isolated under lab/buket-letter/. Reuse the original assets relative to the repository root. The existing site is unmodified. A private preview copy at /buket-letter/ uses the existing Zərf preview service on port 3000. Do not link its root or use its experimental homepage. The public shop tags in Buket-QR.pdf and the private owner proof are strictly separate.

Buket uses the existing three 32-character slots. No shared state or automatic transfer to the shop. A deliberate clipboard action can copy lines for manual entry. The order tests re-enter the same fictional strings into the original editor, never send a message. The photograph, setting and signature are illustrative. They are not part of the price promise. This repository contains no source build project for integrating a new recipient mode or the gift issuance service.

Private QA outputs in /workspace/scratch/buket. See README.md for commands and integration criteria. No release or branch push.

## Verified handoff

- Private interactive path /buket-letter/?s=tea&l=az. Three editable stories in three languages. Separate owner proof /buket-letter/demo-ee379ad3888c/ is synthetic and signed-out status 401 is expected. The existing Zərf private preview service was reused. No public Git or live deployment.
- 24 Chromium/WebKit viewport and language combinations. Native order check passed for three languages in Chromium and AZ in WebKit with identical strings, no send. One early immediate transfer check on AZ showed the sealed form without copied text. Three later instrumented attempts at 0/250/1300 ms selected the right control. Unresolved timing risk, no assurance of a fix. No changes to the native form.
- Three public tag URLs verified on zerf.store in Linux WebKit through the first flower with remote music blocked. Three links and 48 digital reads matched. No physical print, phone, screen reader, Safari, protected issuance or sales verified.
- Review /workspace/scratch/buket/doc/Zerf-Buket-review.pdf. Shop sheet Buket-QR.pdf only. QA and portable patch in Zerf-Buket-QA.zip. Open /workspace/scratch/buket/doc/Zerf-Buket.html for the single-file fallback. The final commit contains only the lab folder. Check git diff c246bd7..HEAD. Recover the lab with the included patch on a clean isolated branch of that base.
- Next decision: compare recall and gift preference in a small paired test, then check one approved synthetic handoff on paper before outreach. No mail setup, campaigns, pricing or real recipients involved.
