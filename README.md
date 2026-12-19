# FrontAccounting Tutorial (English | বাংলা)

A free, bilingual tutorial website for [FrontAccounting](https://frontaccounting.com), the open-source web-based accounting and ERP system.

FrontAccounting-এর জন্য ইংরেজি ও বাংলায় একটি ফ্রি টিউটোরিয়াল ওয়েবসাইট।

**Live site / লাইভ সাইট:** https://nazimfeni.github.io/FrontAccounting_Tutorial/

| Page | For | Covers |
|---|---|---|
| `index.html` | Everyone | Overview, choose a path, how modules post to the General Ledger |
| `user-guide.html` | Business owners, accountants, staff | Accounting basics with a worked example, installation, setup, chart of accounts, inventory, sales, purchases, banking, manufacturing, fixed assets, dimensions, reports, year-end, FAQ, glossary |
| `case-study.html` | Learners who want to practise | One year at a fictional furniture maker, Nodi Furniture Ltd.: 45 dated transactions with the FA screen and GL entry for each, then the year-end reports built from them |
| `developer-guide.html` | PHP developers, implementers | Architecture, folder structure, request lifecycle, GL schema, UI library, security, a complete extension module, hooks, custom reports, Bangla translation, themes |

## Features

- **Language switch** (English / বাংলা) on every page; the choice is remembered in the browser.
- **Colour themes**: Plum (dark, default), Teal (dark), Green (light) and Indigo (light), picked from the swatches in the header and remembered in the browser. Diagrams follow the chosen theme.
- **Real screenshots** of FrontAccounting 2.4.20 with the official demo company, each with English and Bangla captions:
  - **User Guide** (18): login, menus, setup, items, customers, sales, purchases, banking, manufacturing and reports, in the matching chapters.
  - **Developer Guide** (12): System Diagnostics, a document's GL entries, Access Setup, languages, themes, Display Setup and Backup and Restore. The *Build your first extension* chapter has one screenshot per install step, taken while installing the guide's Daily Cash Summary module on 2.4.20, and one of the finished screen.
- **Case study** (`case-study.html`, linked from every page's header): Nodi Furniture Ltd., a fictional Dhaka furniture maker, runs its first financial year (2026) in FrontAccounting in 45 dated steps. They cover 36 kinds of transaction: capital and loan deposits, bank payments and transfers, petty cash, purchase orders, goods receipts and the GRN clearing account, supplier invoices with and without VAT, supplier credit notes, payments with discounts, a US-dollar import with an exchange difference, a fixed asset purchase, an assemble work order with labour and overheads, quotations, sales orders, deliveries, invoices with line discounts and freight, customer credit notes, a cash sale, customer payments with a prompt-payment discount and a bank charge, an inventory adjustment, a location transfer, a VAT payment, a prepayment, an accrual, a bad-debt write-off, depreciation and the year-end close. Each step tells the story, names the FA screen and shows the GL entry FA posts, checked against the FrontAccounting 2.4.20 source. From those entries the page builds the trial balance, profit and loss, balance sheet, customer and supplier balances with ageing, inventory valuation by category and location, bank and petty cash statements, the VAT report, fixed assets valuation and a full general ledger (one expandable account at a time). Every chapter has an *Expand all* / *Collapse all* button.
- **Expandable workflow cards** in the User Guide's first chapter: click Sales and receivables, Purchases and payables, Inventory and production, or Ledger and banking to see its numbered steps, such as Quotation → Sales Order → Delivery Note → Sales Invoice → Customer Receipt → Credit Note. Each step has a one-line description in English and Bangla, plus the real FrontAccounting menu path where its name differs. The Developer Guide's *Debugging and best practice* chapter has six more, each opening into a short how-to: where each change belongs, posting a document from code, a security checklist, debug settings, a safe test routine and how to contribute. The home page has seven under its General Ledger diagram, one per module, each opening into the debit and credit entries that module posts. Its two *Pick your path* cards open to list every chapter of their guide, each linked to that chapter. In the User Guide's *Glossary*, each of the 20 English and Bangla terms opens into a plain-language explanation, with an example or the FA screen and a link to the chapter that covers it. On the home page, each *Official resources* card has a *More* toggle with what you'll find there and when to use it; the title link still opens the site in one click. The home page module, *Pick your path* and resource cards, the User Guide's overview cards, FAQ (click a question to see its answer) and glossary, and the Developer Guide's best-practice and *Other resources* cards each have an *Expand all* / *Collapse all* button that opens or closes the whole group at once. Tables start open and can be folded away one by one or with a *Collapse all* button: the nine tables in six User Guide chapters (accounting basics, interface tour, chart of accounts, inventory, banking, reports), each with a small *Table:* bar, the two reference tables in the Developer Guide's *Database* chapter, and the forms-function table in its *UI and forms library* chapter. All of them use the native `<details>` element, so they work from the keyboard and without JavaScript.
- Hand-drawn **SVG diagrams** (accounting equation, accounting cycle, sales and purchase cycles with journal entries, manufacturing, architecture, request lifecycle) that also switch language.
- Sidebar chapter navigation with current-chapter highlight, reading progress bar, copy buttons on code.
- Plain HTML, CSS and JavaScript: no build step, no dependencies except Google Fonts.

## Run locally

Open `index.html` in a browser, or serve the folder:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

## Publish on GitHub Pages

```bash
git init
git add .
git commit -m "FrontAccounting bilingual tutorial"
git branch -M main
git remote add origin https://github.com/<your-username>/FrontAccounting_Tutorial.git
git push -u origin main
```

Then on GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save**.
The site will be at `https://<your-username>.github.io/FrontAccounting_Tutorial/`. This repository is already published at https://nazimfeni.github.io/FrontAccounting_Tutorial/ and republishes automatically on every push to `main`.

## Project structure

```
FrontAccounting_Tutorial/
├── index.html             Landing page
├── user-guide.html        User guide (EN + BN)
├── case-study.html        Case study: one business year, step by step (EN + BN)
├── developer-guide.html   Developer guide (EN + BN)
├── assets/
│   ├── style.css          Shared styles
│   ├── screens/           FrontAccounting screenshots (PNG)
│   └── app.js             Language switch, copy buttons, chapter highlight
├── tools/case-study/      Python scripts that generate case-study.html (see its README)
├── .nojekyll              Tells GitHub Pages to serve files as they are
├── .gitignore
└── README.md
```

## Rebuilding the case study

`case-study.html` is generated: its journals and reports are calculated from the story in `tools/case-study/`. To change a price, a quantity or a step, edit the scripts, not the HTML, then run:

```bash
python tools/case-study/page.py
```

The build checks that the books balance (trial balance, ledgers, inventory, VAT, balance sheet) before it writes the page. See [tools/case-study/README.md](tools/case-study/README.md).

## How translation works / অনুবাদ কীভাবে কাজ করে

Every translatable block exists twice, marked with the `lang` attribute:

```html
<p lang="en">Create the customer first.</p>
<p lang="bn">প্রথমে গ্রাহক তৈরি করুন।</p>
```

CSS hides the language that is not selected. To add or edit content, always write both versions side by side. Short inline text uses `<span lang="en">…</span><span lang="bn">…</span>`. Text inside SVG diagrams uses two `<text>` elements at the same position.

To add a third language later, add a button with `data-setlang="xx"`, a hide rule in `assets/style.css`, and the `lang="xx"` blocks.

## Disclaimer

This is an independent community tutorial and is not affiliated with the FrontAccounting project. FrontAccounting is free software released under the GNU GPL. Examples use sample figures. Written for FrontAccounting 2.4; menu names and function signatures can differ slightly between releases.
