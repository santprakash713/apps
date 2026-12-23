# Sant Prakash All Apps

The GitHub Pages site at https://santprakash713.github.io/apps/ : a hub page that lists every app, one page per app, and a download button per app that points at a GitHub release in this repository.

## The apps on the site

| App | Page | Package | Version | versionCode | APK size | Android |
| --- | --- | --- | --- | --- | --- | --- |
| Notepad | `notepad.html` | com.sant.notepad | 6.27 | 34 | 210,797,954 | 5.0 |
| Accessible Games | `accessible-games.html` | com.sant.accessiblegames | 3.37.0 | 139 | 24,817,780 | 10 |
| Earth of technology for the blind screen recorder | `screen-recorder.html` | com.earth.screenrecorder | 1.4 | 13 | 902,887 | 5.0 |
| APK Signer | `apk-signer.html` | com.sant.apksigner | 1.05 | 177 | 137,205,306 | 5.0 |
| Secret Recorder | `secret-recorder.html` | com.sant.secretrecorder | 1.1 | 2 | 62,273 | 10 |
| Earth of technology for the blind | `earth-of-technology.html` | com.pastwisdom.commandeditor | 3.5 | 18 | 16,635,235 | 10 |
| Alpha TTS | `alpha-tts.html` | com.sant.drishti | 1.2 | 18 | 41,315,405 | 5.0 |

Checked on 23 December 2026 by reading `versionName`, `versionCode` and `minSdkVersion` out of each APK's own AndroidManifest.xml, not from filenames.

## Files

- `index.html` - the hub. One card per app: version, versionCode, one line about the app, the download button, size and Android version, what is new, and a link to the app's own page. It deliberately carries no long feature lists, so a stale copy of an app's features cannot live here.
- `notepad.html`, `accessible-games.html`, `screen-recorder.html`, `apk-signer.html`, `secret-recorder.html`, `earth-of-technology.html`, `alpha-tts.html` - one page per app, with the full description.
- `join.html` - the room invite landing page, served at https://santprakash713.github.io/apps/join . Room invite links are `https://santprakash713.github.io/apps/join?room=<id>`; this page is what a phone without the app (or before Android verifies the link) shows. It offers the Accessible Games download and asks the reader to tap the same link again after installing.
- `whatsapp-group-guidelines.html` - the rules of the WhatsApp group, in Hindi, with the Join Group button and every link.
- `privacy-screen-recorder.html` - the screen recorder's privacy policy.
- `sitemap.xml` - every page on the site. Update it when a page is added.
- `robots.txt` - allows crawlers and points at the sitemap.
- `google4e13b7208d99a7d8.html` - Google Search Console site verification.
- `release-manifest.json` - one entry per app: release tag, title, notes, asset filename, exact size, md5, and the public Google Drive part URLs the APK is downloaded from.
- `publish-apks.py` - downloads each entry, checks its size and md5, and creates or updates its GitHub release.
- `.github/workflows/publish-apks.yml` - runs `publish-apks.py` from the Actions tab, with an input naming one app key or `all`.

The host root (https://santprakash713.github.io/) is a separate repository, `santprakash713.github.io`, holding `index.html` and the `robots.txt` that Google actually reads, with the sitemap line pointing here. That repository also holds `.well-known/assetlinks.json`, the Android app-link statement for com.sant.accessiblegames (package, relation and the signing certificate's SHA-256), plus an empty `.nojekyll` file: without it GitHub Pages' Jekyll build drops dot-folders and the file returns 404. A new signing key means a new fingerprint in that file.

## Publishing a new build (APK and site together)

GitHub's web upload refuses files over 25 MB and so does the Drive upload tool, which is why the large APKs are published through Actions.

1. Get the new APK to Google Drive as public part files (the app's own update feed already holds them: `<app>-update.json` has `partUrl1..N`, `sizeBytes` and `md5`).
2. Update that app's entry in `release-manifest.json`: new `tag` (`<app>-<version>`), `title`, `notes` (the changelog lines), `filename`, `size`, `md5`, `urls`.
3. Actions -> "Publish app APKs to releases" -> Run workflow -> `all`, or just that app's key.
4. When the run is green, check the release has the asset, then update the site in the same step: the app's page (version line with versionCode, download link, size, "What is new"), the app's card on `index.html`, and `lastmod` in `sitemap.xml`.
5. After the commit, open Search Console for the property https://santprakash713.github.io/apps/ and use URL inspection to request indexing for the changed pages.

## A trap when uploading files in the browser

GitHub's upload page keeps a name counter for the session: if a file with the same name was staged once already, the next one is staged as `name (2).ext` and committing it creates a stray second file instead of replacing the first. That is how `accessible-games (2).html` and two extra sitemaps once ended up in this repository.

So after uploading, read the file name the page shows before pressing Commit. It must be exactly the real name. If it has a "(n)" in it, close that tab, release the browser and start a fresh session, then upload again. After any upload, check the repository listing for stray `name (n).ext` files and delete them from the file page's menu (More file actions, Delete file).

## The rule for every new build

Whenever a new build of any app is made, it goes up here in the same step: a new release with the new APK, and the version number, size and "what is new" on both the app's page and the hub. The version shown must match the version inside the APK and in the app's own update feed, never a guess and never a filename.

## Changing the group rules

The group name, "Earth of technology for the blind", appears in two places on that page and both are marked with an HTML comment: the line just above the "WhatsApp Group Guidelines" heading, and the first sentence of the intro. Change both, and the two meta descriptions if the name changes.

The rules on `whatsapp-group-guidelines.html` are one `<li>` per rule, inside `<ol class="rules">`, between the two HTML comments that mark the start and the end of the list. To change a rule, edit that one `<li>`; to add one, copy a line and change its words; to remove one, delete its line. The greeting and the closing thank-you are plain `<p>` paragraphs just before and after the list. The numbers are made by the list itself, so adding, removing or reordering a rule keeps the numbering right. Then refresh the page's `lastmod` in `sitemap.xml`.

## Adding a new app page

1. Copy an existing app page and keep its head, styles and structure. Change the title, meta description, the JSON-LD `name`, `softwareVersion`, `downloadUrl`, the heading, the version line, the download button and the "What is new in X" list.
2. Add the app to `index.html`: the nav list item, the card, and the JSON-LD ItemList entry.
3. Add the app to `release-manifest.json` and publish its release with the workflow.
4. Add the new page's URL to `sitemap.xml` with today's date as `lastmod`, and refresh `lastmod` on any page whose text changed.
