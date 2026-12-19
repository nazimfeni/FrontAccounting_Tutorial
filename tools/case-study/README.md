# Case study generator

These scripts build [`case-study.html`](../../case-study.html), the year at Nodi Furniture Ltd. Every journal entry and every report on that page is calculated here, so change the story in the scripts, never in the HTML.

## Build the page

You need Python 3 (tested with 3.15). It uses only the standard library.

```bash
python tools/case-study/page.py
```

This overwrites `case-study.html` at the repository root. To write somewhere else, give a path: `python tools/case-study/page.py /tmp/preview.html`.

## The files

| File | What it holds |
|---|---|
| `model.py` | Chart of accounts (English and Bangla names, class, group), items, locations, customers, suppliers, desk and chair prices, VAT rate, and the posting helpers `J` (a journal), `MOVE` (a stock movement, with weighted average cost) and `VATL` (a VAT line) |
| `story.py` | The 45 steps, in date order. Each step has its date, chapter, transaction type, title, story, FA menu path and note in both languages, followed by its postings |
| `build.py` | Totals the postings, runs the checks, and builds the journal tables and every report |
| `page.py` | The page text, the setup tables and the layout. It writes the HTML file |
| `shots.py` | The FrontAccounting screenshots for each step (`STEP_SHOTS`) and report chapter (`REPORT_SHOTS`), with English and Bangla captions. The images are `assets/screens/case-*.png` |
| `head.html`, `foot.html` | The page's header (with the site menu) and footer, copied from the other pages |

## Changing the story

- **Prices and quantities:** `DESK_PRICE`, `CHAIR_PRICE` and `VAT` are at the top of `model.py`; the work order size is `WOQ` in `story.py`. Invoice totals, VAT, payments, the VAT payment in July and all reports follow automatically.
- **A new step:** call `step(...)` in `story.py` at the right date, then `J(...)` for each GL document it posts. A debit is a positive amount and a credit is negative. A line on 1200 or 2100 must name the customer (`C('name')`) or supplier (`S('name')`). Add `MOVE(...)` for stock and `VATL(...)` for VAT.
- **Step numbers:** the chapter ranges in the table of contents (`TOC` in `page.py`) are checked when you build. If you add or remove a step, update the ranges there. Also update the step numbers quoted in the text: the rent note mentions steps 30 and 44, and the insurance note mentions step 44.

## Screenshots

The screenshots come from a real FrontAccounting 2.4.20 company in which all 45 steps were entered with the data in `story.py`. Its GL was compared with the page's journals, step by step and account by account, and they agree. If you change the amounts in the story, the old screenshots no longer match: enter the changed steps in FA again and replace their images, or remove their entries from `shots.py`.

Step 15 avoids a bug in FA 2.4.20. A supplier credit note made against received (GRN) items posts the inventory line on the wrong side, lowers the item's average cost and books the difference to 4450. The cause is fix 5745 in `purchasing/includes/db/invoice_db.inc`, which moved the `$taxfree_line` calculation above the line that makes the quantity negative. The story therefore returns the chairs with a credit note that has GL lines (5040 and 2150), followed by an inventory adjustment of −2.

## Checks that run on every build

The build stops with an error, and writes nothing, if any of these fail:

- every journal balances, and so does the trial balance
- the goods received clearing account (1550) and work in progress (1530) end at zero
- each inventory account (1510, 1520, 1540) equals the value of its stock
- customer balances add up to 1200, and supplier balances to 2100
- the VAT report agrees with account 2150
- assets equal liabilities plus equity plus the year's profit
- the profit and loss result equals the profit used on the balance sheet

## Posting rules

The entries follow FrontAccounting 2.4.20 with its default chart of accounts (`sql/en_US-new.sql`). If you add a new kind of transaction, check how FA posts it in the source before you write its journal:

| Document | Where FA posts it |
|---|---|
| Goods received, supplier invoices and credit notes | `purchasing/includes/db/grn_db.inc`, `invoice_db.inc` |
| Supplier payments | `purchasing/includes/db/supp_payment_db.inc` |
| Deliveries, invoices, credit notes, customer payments | `sales/includes/db/sales_delivery_db.inc`, `sales_invoice_db.inc`, `sales_credit_db.inc`, `payment_db.inc` |
| Exchange differences on allocation | `includes/banking.inc` (`exchange_variation`) |
| Work orders | `manufacturing/includes/db/work_orders_db.inc`, `work_order_costing_db.inc`, `work_order_produce_items_db.inc` |
| Stock adjustments | `inventory/includes/db/items_adjust_db.inc` |
| Bank transfers | `gl/includes/db/gl_db_banking.inc` |
| Depreciation | `fixed_assets/includes/depreciation.inc`, `fixed_assets_db.inc` |
| Year-end close | `admin/db/fiscalyears_db.inc` (`close_year`) |
