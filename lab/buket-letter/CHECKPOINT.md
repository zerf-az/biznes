# Buket • private test only

Branch prototype/buket-letter is based on c246bd77c897ed485fef4923c24bcdb2b29fc9f8. Do not merge or deploy this directory. Existing homepage, checkout, gift pages and older experiments stay untouched.

Baseline from integration/night-review 8dfe350. The original public demonstration tag encodes https://zerf.store/numune/buket/ and opens the example for Nərgiz, with a sample badge and a sales link. It is not a customer gift. The older owner-only address requires sign-in.

Fresh catalogue run in /workspace/scratch/buket collected 26 distinct homepage links, 26 public HTTP 200 responses and mobile 390×844 covers and reveals. Hypothesis for Buket: a named envelope and one deliberate opening can get the recipient to a specific memory sooner. Test only fictional material. Compare against the same recipient and words in the current editor. Preserve the public route separately. No proof of demand, print reliability or personal delivery.

## Implementation

The prototype is isolated under lab/buket-letter/. Reuse the original assets relative to the repository root. The existing site is unmodified. A private preview copy at /buket-letter/ uses the existing Zərf preview service on port 3000. Do not link its root or use its experimental homepage. The public shop tags in Buket-QR.pdf and the private owner proof are strictly separate.

Buket uses the existing three 32-character slots. No shared state or automatic transfer to the shop. A deliberate clipboard action can copy lines for manual entry. The order tests re-enter the same fictional strings into the original editor, never send a message. The photograph, setting and signature are illustrative. They are not part of the price promise. This repository contains no source build project for integrating a new recipient mode or the gift issuance service.

Private QA outputs in /workspace/scratch/buket. See README.md for commands and integration criteria. No release or branch push.
