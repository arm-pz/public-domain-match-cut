# The ten libraries

Checked from a Linux box on 2026-12-05 unless marked otherwise. Endpoints change; if one fails, read the library's own API page rather than guessing.

| Library | How to search | Licence to trust | Notes |
| --- | --- | --- | --- |
| Wikimedia Commons | `https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=filetype:bitmap+<shape-word>&gsrnamespace=6&gsrlimit=20&prop=imageinfo&iiprop=url|extmetadata&format=json` | `extmetadata.LicenseShortName` must read `Public domain`, `CC0` or `PDM`. Reject `CC BY`, `CC BY-SA`, GFDL and anything with a "non-free" template. | Checked, works unauthenticated. Mixed licences are the norm here, so filter every item. Photographs of modern buildings or artworks can carry a separate rights note. |
| Europeana | `https://api.europeana.eu/record/v2/search.json?wskey=<key>&query=<word>&reusability=open&media=true&qf=TYPE:IMAGE` | `rights` must be `Public Domain Mark` or `CC0` (URLs under `creativecommons.org/publicdomain/`). | Needs a free API key from the user; not tested here. Many items are "free access" but not open: use the `reusability=open` filter and still read `rights`. |
| Internet Archive | `https://archive.org/advancedsearch.php?q=<word>+AND+mediatype:image&fl[]=identifier&rows=20&output=json`, then `https://archive.org/metadata/<identifier>` | The item's `licenseurl` must be a public-domain or CC0 dedication, or the item states "No known copyright restrictions". | Checked, search works. Many uploads have no licence field: skip them. |
| Library of Congress | `https://www.loc.gov/photos/?q=<word>&fo=json` | Read `rights_advisory` on the item; use only "No known restrictions on publication" or explicit public-domain statements. | From this box the endpoint answered with a bot-check page, so it was not verified. If you get HTML instead of JSON, skip it and say so. |
| Smithsonian Open Access | `https://api.si.edu/openaccess/api/v1.0/search?q=<word>+AND+online_media_type:Images&api_key=<key>` | `content.descriptiveNonRepeating.metadata_usage.access` must be `CC0`. | Needs a free api.data.gov key; not tested here. Only items marked CC0 count. |
| Rijksmuseum | Search through the museum's open data services at `https://data.rijksmuseum.nl/`, or its image IDs through Wikimedia Commons | Items labelled Public Domain or CC0 on the object page. | Not tested here; the older `rijksmuseum.nl/api` key scheme has changed, so read the current docs first. |
| The Met | `https://collectionapi.metmuseum.org/public/collection/v1.1/search?hasImages=true&isPublicDomain=true&q=<word>&limit=50`, then `/public/collection/v1/objects/<id>` | `isPublicDomain` must be `true`; use `primaryImage` and `objectURL`. Credit line is `creditLine`. | Checked. The old `/v1/search` endpoint was retired on 2026-10-01; use `/v1.1/search`. No key needed, stay under 80 requests a second. |
| New York Public Library | `https://api.repo.nypl.org/api/v2/items/search?q=<word>&publicDomainOnly=true` | `publicDomainOnly=true` plus the item's own rights statement. | Needs a free token; not tested here. |
| NASA Image Library | `https://images-api.nasa.gov/search?q=<word>&media_type=image` | NASA imagery is generally not copyrighted, but check each item's `secondary_creator` and description for credited third parties; skip images of people, logos and partner-owned work. | Checked, works unauthenticated. Use the `~orig` or `~large` file listed in the item's `collection.json`. Record licence as `Public domain (NASA)`. |
| National Gallery of Art | Open-data CSVs and IIIF images from `https://github.com/NationalGalleryOfArt/opendata` | Only objects that have an open-access image (the dataset's image rows) count; licence is CC0. | Not tested here. Pull the CSV once and filter locally. |

## Traps

- "Public domain" is jurisdiction-dependent. Prefer items a library explicitly marks CC0 or Public Domain Mark over your own reading of an author's death date.
- A museum's CC0 covers its dataset and its public-domain images. A museum photo of a living artist's work is not covered.
- Keep the licence text exactly as the page shows it; the build script refuses strings that are not a public-domain or CC0 dedication.
