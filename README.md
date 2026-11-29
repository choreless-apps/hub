# Choreless

**Small Windows tools for office chores.** One job each, files stay on your PC, originals left
alone, and a one-time price.

Website: **<https://choreless.pages.dev>**

This repository holds the source of that website. The tools themselves are not open source; get
them from their websites or the Microsoft Store.

## The tools

### Link Migrator for Excel, Word and PowerPoint

Fix every broken Excel, Word and PowerPoint link after a file server or SharePoint move. It finds
every link inside a folder of documents, shows which ones are broken and why, and rewrites old
paths to new ones in safe copies.

- Scanning is free. $49 one-time to apply changes (2 PCs); $149 a year for technicians.
- Windows 10 and 11, 64-bit. No Office or Python needed.
- [Website and help](https://office-link-migrator.choreless.workers.dev/?ref=hub) ·
  [Microsoft Store](https://apps.microsoft.com/detail/9NS6HLT4ZPGS)

### Splitmark

Split one combined PDF of invoices, statements or payslips into separate files, named from their
own text, such as the invoice number and the customer.

- Free trial with every feature, up to 10 files per run. $49 one-time, for up to 2 PCs. No subscription.
- Windows 10 (1809 or later) and 11, 64-bit. No administrator rights needed.
- [Website and help](https://splitmark.choreless.workers.dev/?ref=hub) ·
  [Microsoft Store](https://apps.microsoft.com/detail/9N6SXDRKVV0M)

## Articles

[The blog](https://choreless.pages.dev/blog/) explains how to do these jobs by hand first, with
the tools you already have, and where the manual way stops working. Every article is meant to be
useful whether or not you ever use a Choreless tool.

## Privacy

Your documents never leave your PC: the tools process files on your PC, and their only internet
connection is activating and occasionally re-checking the licence. The website sets no cookies and counts page views anonymously with Cloudflare
Web Analytics. Details: [website privacy](https://choreless.pages.dev/privacy/), and each tool's own
privacy policy on its website.

## Contact

Email **choreless.apps@outlook.com**. Questions about a tool are also answered on its help page:
[Link Migrator help](https://office-link-migrator.choreless.workers.dev/help?ref=hub) ·
[Splitmark help](https://splitmark.choreless.workers.dev/help?ref=hub).

Choreless is run by Aayush Choudhary, an individual software developer in Pune, India.

## About this repository

The website is a plain static site: Markdown and one settings file, turned into HTML by a Python
script (`build.py`), with no JavaScript of its own and no third-party fonts or trackers. It is
hosted on Cloudflare Pages.

```
content/   the pages, the articles and the product facts (site.toml)
static/    stylesheet, icons, images and security headers
build.py   builds the site and checks its links, alt text and article headers
```

To build it yourself: `pip install markdown`, then `python3 build.py`; the site appears in `dist/`.

## Licence

© 2026 Aayush Choudhary. All rights reserved. The articles, images and product descriptions may
not be republished without permission. The source is public so readers can see how the site works.

Microsoft, Windows, Excel, Word, PowerPoint and SharePoint are trademarks of the Microsoft group of
companies. Choreless is not affiliated with Microsoft or Adobe.
