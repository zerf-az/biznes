# Zərf • Buket / owner test only

No edits to the published homepage, gallery, sample or checkout. Do not merge this directory into GitHub Pages. There are three different things to try.

1. **Public tags.** Buket-QR.pdf has three clickable 65 × 95 mm cutouts. All target the existing /numune/buket/ demo on zerf.store. The original AZ target is unchanged. RU and EN set a fictional name and language via the existing fragment format. A fragment can be read by anyone with the URL. Never put customer content in these codes. These examples show the original sales prompt and a generic sender. The printed short path is an AZ fallback. Do not issue these with a purchase.
2. **Editor prototype.** Open /lab/buket-letter/?s=tea&l=az from a repository-root server. Try s=sea or book and l=ru or en. The private preview copy uses /buket-letter/ instead. The assets are from the same main revision. No fonts, music, trackers, customer files or APIs are loaded from outside. The current tab holds edits in memory. The clipboard action is intentional and the copied text may remain on the device. Typing words does not produce an order or update a QR code. The live link in the editor opens the unmodified site with no personal values.
3. **Owner proof.** proof.py only handles a hard-coded test gift for Əsmər. It enters synthetic values through the editor, checks the result, produces a separate recipient-only view in a private Zərf preview folder and checks it in a fresh local browser context before generating a QR. The path is a digest of public fixture files for reproducibility, not a privacy mechanism. It decodes the image, opens that exact path on the local preview server and checks the contents again. Owner authentication outside the environment is still required. No claim of real cross-device delivery. For this reason the proof QR appears only in the owner's review. No customer records or uploads are supported. The publication tool and this prototype are not connected.

## Reproduce locally

Use a **clean checkout of this branch**. Do not expose a repository with a .git directory via a public server. Run from its root on Linux with Chromium in /usr/bin, Python 3.12, Playwright and its WebKit installed. For tags install reportlab, qrcode, Pillow, pymupdf, zxing-cpp, numpy and opencv-python-headless plus Debian fonts-noto-core. Point AXE to an existing local axe-core 4.10.3 axe.min.js for additional checks. If WebKit is not in Playwright's normal path set WK to its launcher. No cloud service is required for the local screens.

Terminal 1

    python -m http.server 3671 --bind 127.0.0.1

Terminal 2

    cd lab/buket-letter
    export QA="$(mktemp -d)"
    mkdir -p "$QA/doc"
    python build.py "$QA/doc/Zerf-Buket.html"
    python check.py keys chromium webkit
    env -u WK python compare.py az ru en slow
    # Optional WebKit comparison in its own output directory
    if [ -n "$WK" ]; then QA="$QA/same" python compare.py az; fi
    python rapid.py
    python tags.py "$QA/doc"

Use a fresh QA directory per run. Optional live GET test of the three fixed public samples

    python tags.py "$QA/doc" --public
    lab="$PWD"
    (cd "$QA" && python "$lab/scan_recipient.py")

Run the 26-cover test separately. Start the same local server on port 3670 from clean main c246bd7. Run catalog.py from a fresh directory with local /tmp/axe.js. This makes HEAD requests only to the 26 public sample links. For the owner-only fixture, use an isolated Zərf preview copy with main assets at its root and the four files index.html, letter.css, letter.js, moments.js inside buket-letter/. Never point this command at a production checkout. Pass the corresponding private Cloud URL with a trailing slash.

    PORT=3000 ROUTE=/buket-letter/ python proof.py "$PRIVATE_PREVIEW_ROOT/buket-letter" "$AUTHENTICATED_PREVIEW_URL" "$QA"

Production changes cannot be reviewed from this checkout. The integration point is the **source** template behind /numune/buket/ and the corresponding manufacturing view. Add a versioned optional recipient mode only for newly approved gifts. Keep legacy rendering as default. Use three 32-character fields from the current editor. Do not infer approval to include a photo, sender name or memory from the draft. Require an explicit signed-off snapshot, verify the exact rendered recipient and content in a clean browser, then encode that verified HTTPS URL, with no names or letter content in the address. Validate the final PDF and physical print before handing over. Give the florist a label and an order reference only. A scannable label is accessible to anyone handling it. Provide an independently conveyed PIN or recipient access check for sensitive gifts, revocation, deletion, a stated lifetime and a recovery path. No expiry or delivery promise has been added.

For the original keyboard issue, keep the covered scene inert until it is available, disable the read button while hidden, move focus to a visible control when the gate opens and restore focus on exit. Test with real assistive technology in addition to the supplied accessibility snapshot. Never patch the minified bundle. Compare production main and the Page build again before any separately approved release.
