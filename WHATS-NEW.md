# BuildQuote India v8: what changed

## Your address
`https://YOUR-DOMAIN.in` is replaced everywhere with
`https://supportbitomancy-lab.github.io/BuildQuote/` (canonical tags, sitemap.xml, robots.txt, all landing pages).
Note: GitHub project sites only read `robots.txt` from the root of the host, so submit
`https://supportbitomancy-lab.github.io/BuildQuote/sitemap.xml` in Google Search Console instead.
Approving listings yourself is unchanged: listings still go live only when you merge them into `listings.json`.

## New in Land → GPS land survey
- Land record details: owner, father/husband, khata, khesra, mauza, thana, halka/anchal, district, state, land type,
  area as per record (with % difference from the surveyed area) and chauhaddi (four boundaries).
  Saved with every survey; shown in the report, WhatsApp text, GeoJSON, KML and CSV.
- Import GPX, KML, KMZ, GeoJSON and CSV (drop a file or choose one). Walked tracks are simplified to corners.
  Record details stored in a GeoJSON/KML export are read back in.
- WhatsApp sharing and "Share with sketch" (phone share sheet with the drawing attached).
- Road-facing detection: OpenStreetMap lookup, or "I am on the road" with GPS, or choose manually.
  Feeds the setback tool and the Auto plan (road side N/E/S/W, frontage and depth).
  Auto plan & Vastu also has a "Detect road side from my GPS survey" button.
- Backup and restore of all saved surveys (.json).

## New tabs in Land
- Unit converter: sq ft, sq m, gaj, decimal/cent, katha, dhur, bigha, acre, hectare, guntha, marla, kanal, ground, are.
  Custom katha size, length x width, land price with stamp duty and registration cost.
- Filling & levelling: uniform raise or spot-level grid (cut and fill, balanced target), settlement allowance,
  brass, truck loads, weight, layers, cost, and "Add to BOQ".

## SEO / PWA
- New landing pages: land-unit-converter.html, land-filling-calculator.html; sitemap updated.
- Service worker cache bumped to bq-v8 so existing visitors get the update.

## v8.1: photos for listings, land and ads
- Marketplace and Real estate "Post a listing" now has Take photo / Choose photos (up to 4): material, shop, plot or property.
  Photos are resized to 1280 px and re-encoded on the phone, which also removes hidden GPS/EXIF location data.
- Listing cards show a photo gallery (tap to enlarge, swipe thumbnails). Listings without photos show a neutral icon.
- Advertise form and the ad/business payment form accept a logo or banner image (up to 2).
- A web link cannot carry photos, so:
  - GitHub route: after you press Post, a "Step 2" box lets you save the photos and drag them into the GitHub issue.
  - WhatsApp route: on phones the share sheet sends the photos with the message. On other devices you attach them in the chat.
  - Ad requests: the share sheet is used on phones, or you attach the saved photos to the email.
- Publishing (replace these two files in your repo):
  - `.github/scripts/add_listing.js` (new version): when you label an issue `approved`, it downloads the photos from the issue,
    accepts only real JPG/PNG/WebP files up to 3 MB from GitHub's own upload hosts, saves them to `listing-images/`, and writes
    their paths into `listings.json`. Photos named in the JSON block are ignored.
  - `.github/workflows/add-listing.yml` (new version): also commits the `listing-images` folder.
- Showing an ad image: add `img:'ads/yourfirm.jpg'` to its entry in the `ADS` list and upload the picture to an `ads/` folder
  in the repo (or use a full https:// image link).
- Always review the photos in the issue before adding the `approved` label.
