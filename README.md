# Still Light

A Micro.blog adaptation of the Still Light Ghost theme used at [Four Sides](https://foursides.ca/), built on [Micro.blog’s Blank theme](https://github.com/microdotblog/theme-blank).

Still Light keeps the original self-hosted **Syne** display face, **Outfit** body face, cream paper (`#f7f5ee`), navy (`#043561`), blue (`#1273aa`), teal and gold accents (`#f8b024`). The downloaded Ghost stylesheet is reused with its two font URLs changed to embedded WOFF2 data URLs; a small additional stylesheet adapts it to Micro.blog. Fonts and their licences are included, with no Google Fonts request.

## Install on Micro.blog

1. Under **Design**, choose the **Blank** design.
2. Open **Edit Custom Themes** and create a **New Theme** named **Still Light**.
3. Use the option to clone a GitHub repository and enter this repository’s public URL.
4. Select Still Light as your custom theme, save, and rebuild your blog.

These steps follow Micro.blog’s [custom theme documentation](https://help.micro.blog/t/custom-themes/59). Micro.blog’s custom-theme clone skips binary files, so the CSS embeds the two exact WOFF2 fonts as text data URLs. The standalone font files remain in the repository for source attribution and local use; the installed design does not depend on their being copied. Preview before switching a live site. No Ghost templates, membership scripts, or Ghost installation are needed.

The displayed blog name is **micro Four Sides**, set by `params.stilllight_title`; edit or remove that setting to use another name. Micro.blog supplies your posts, menu, domain, author, and feed settings. Existing navigation pages appear in the menu. Archive and Photos links are included automatically. The Subscribe buttons open your native Micro.blog Subscribe page when a page with the `/subscribe/` path exists. Micro.blog creates this page when email newsletters are enabled. Otherwise, both buttons link to https://foursides.ca/. RSS remains a separate footer link.

## Home page and appearance

- Posts with a **Featured** category (or lowercase **featured**) appear in the featured section. The newest is the lead; the next three appear below it. Older featured posts are available under “More featured writing”.
- A featured post uses its first Micro.blog photo as its image. A `featured_image` front matter URL can override it. Posts without images remain readable text features.
- All posts, including featured posts, appear chronologically in Latest writing. Titled posts and untitled notes retain their full content. Home and category pages paginate using the blog’s page size.
- Archive lists all posts and categories. Photos uses Micro.blog’s `photos` metadata. Normal pages and post permalinks have a narrower reading column.
- The menu’s Appearance control follows the system setting by default. Light and dark choices persist locally. It remains readable when JavaScript or local storage is unavailable.
- The optional `params.stilllight_tagline` setting supplies the small line below the site name. It defaults to “Personal Writings of James McCullough”; edit or remove it in `config.json` for another blog.

Custom CSS still loads after the theme styles. Micro.blog plug-in CSS, HTML, JavaScript, IndieWeb discovery links, RSS, JSON feeds, podcast feeds and the custom footer hook remain available. If your blog sets `params.include_conversation` to true, post pages include Micro.blog conversations.

## Local preview

The sample content under `exampleSite` is only a development fixture; Hugo does not publish that directory as blog content when this repository is installed as a theme.

Use Hugo **0.91.2**, compatible with Micro.blog’s legacy template API:

```sh
hugo --source exampleSite --destination /tmp/still-light-preview
python3 -m http.server 8765 --directory /tmp/still-light-preview
```

Open <http://localhost:8765/>. The sample photograph is referenced from Four Sides’ existing Micro.blog CDN URL and requires a connection. The production theme does not include sample posts or a fixed photograph.

`python3 scripts/check-preview.py /tmp/still-light-preview` checks the built fixture’s pages, pagination, feeds, assets, and metadata. This does not replace a preview with real Micro.blog content; publishing in an authenticated Micro.blog account has not been tested here.

## Source and licences

The original Blank templates and their MIT licence remain in this repository. `GHOST-THEME-LICENSE` covers the source Still Light assets, taken from `still-light-draft-1.1.0.zip` in the supplied November 27, 2026 build. Font licence files sit beside the bundled fonts. No private build reports or Ghost export content are included.
