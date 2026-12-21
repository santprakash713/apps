# Sant Prakash All Apps

The GitHub Pages site at https://santprakash713.github.io/apps/ : one page per app, a hub page that lists them, and a download button per app that points at a GitHub release in this repository.

## Files

- `index.html` - the hub. Lists every app, and carries the version, download button and "what is new" for each.
- `notepad.html`, `accessible-games.html` - one page per app.
- `whatsapp-group-guidelines.html` - the rules of the WhatsApp group, in Hindi, with the Join Group button and every link.
- `sitemap.xml` - every page on the site. Update it when a page is added.
- `robots.txt` - allows crawlers and points at the sitemap.
- `google4e13b7208d99a7d8.html` - Google Search Console site verification.

The host root (https://santprakash713.github.io/) is a separate repository, `santprakash713.github.io`, holding `index.html` and the `robots.txt` that Google actually reads, with the sitemap line pointing here.

## Changing the group rules

The group name, "Earth of technology for the blind", appears in two places on that page and both are marked with an HTML comment: the line just above the "WhatsApp Group Guidelines" heading, and the first sentence of the intro. Change both, and the two meta descriptions if the name changes.

The rules on `whatsapp-group-guidelines.html` are one `<li>` per rule, inside `<ol class="rules">`, between the two HTML comments that mark the start and the end of the list. To change a rule, edit that one `<li>`; to add one, copy a line and change its words; to remove one, delete its line. The greeting and the closing thank-you are plain `<p>` paragraphs just before and after the list. The numbers are made by the list itself, so adding, removing or reordering a rule keeps the numbering right. Then refresh the page's `lastmod` in `sitemap.xml`.

## Adding a new app page

1. Copy an existing app page (`accessible-games.html` is the most current example) and keep its head, styles and structure. Change the title, meta description, the JSON-LD `name`, `softwareVersion`, `downloadUrl`, the heading, the version line, the download button and the "What is new in X" list.
2. Add the app to `index.html`: the nav list item, the section with the same fields, and the JSON-LD ItemList entry.
3. Add the new page's URL to `sitemap.xml` with today's date as `lastmod`, and refresh `lastmod` on any page whose text changed.
4. Publish a release here: tag `<app>-<version>` (for example `accessible-games-3.30.0`), asset `<App>-<version>.apk`, and point the page's download link at `https://github.com/santprakash713/apps/releases/download/<tag>/<file>`.
5. After the commit, open Search Console for the property https://santprakash713.github.io/apps/ and use URL inspection to request indexing for the changed pages.

## The rule for every new build

Whenever a new build of any app is made, it goes up here in the same step: replace the old APK with a new release, and replace the version number and version text on the page. The version shown must match the version in the app's own update feed, not a guess.
