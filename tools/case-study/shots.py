# -*- coding: utf-8 -*-
"""Screenshots of the story entered in FrontAccounting 2.4.20.

Every step of story.py was keyed into a real FA 2.4.20 company (Nodi Furniture Ltd.),
and its GL was checked against the journals on the page, step by step and account by
account. These are the screens from that run, stored in assets/screens/ as case-*.png.

STEP_SHOTS: step number -> list of (file, width, height, caption_en, caption_bn)
REPORT_SHOTS: report section id -> same
"""

STEP_SHOTS = {
 1:  [('case-s01-deposit.png', 1100, 553, 'Bank Account Deposit Entry: Farhana\'s starting capital paid into the current account.', 'Bank Account Deposit Entry: ফারহানার প্রারম্ভিক মূলধন চলতি হিসাবে জমা।')],
 4:  [('case-s04-transfer.png', 1100, 405, 'Bank Account Transfer Entry: cash moved from the current account to petty cash.', 'Bank Account Transfer Entry: চলতি হিসাব থেকে ক্ষুদ্র নগদ তহবিলে টাকা স্থানান্তর।')],
 5:  [('case-s05-po.png', 1100, 680, 'Purchase Order Entry. An order has no GL entry until goods arrive.', 'Purchase Order Entry। পণ্য না আসা পর্যন্ত অর্ডারের কোনো জিএল এন্ট্রি হয় না।')],
 6:  [('case-s06-receive.png', 1100, 476, 'Receive Purchase Order Items: the delivery that posts inventory against 1550.', 'Receive Purchase Order Items: যে প্রাপ্তি 1550-এর বিপরীতে মজুদ পোস্ট করে।')],
 7:  [('case-s07-supp-invoice.png', 1100, 797, 'Supplier Invoice for the received items: it clears 1550 and raises the payable.', 'গৃহীত পণ্যের Supplier Invoice: এটি 1550 খালি করে এবং দেনা তৈরি করে।')],
 8:  [('case-s08-direct-invoice-usd.png', 1100, 757, 'Direct Supplier Invoice in US dollars. FA converts at the rate for the invoice date.', 'ডলারে Direct Supplier Invoice। FA ইনভয়েসের তারিখের রেটে রূপান্তর করে।')],
 10: [('case-s10-fixed-asset-purchase.png', 1100, 692, 'Fixed Assets Purchase: the van bought on credit from the dealer.', 'Fixed Assets Purchase: ডিলারের কাছ থেকে বাকিতে ভ্যান কেনা।')],
 14: [('case-s14-supp-invoice-vat.png', 1100, 823, 'Supplier Invoice with 15% input VAT.', '15% ইনপুট ভ্যাটসহ Supplier Invoice।')],
 15: [('case-s15-supp-credit.png', 1100, 895, 'Supplier Credit Note with two GL lines, the workaround described above.', 'দুটি জিএল লাইনের Supplier Credit Note, উপরে বর্ণিত বিকল্প পথ।'),
      ('case-s15-adjustment.png', 1100, 600, 'Inventory Adjustment: −2 chairs at their average cost.', 'Inventory Adjustment: গড় খরচে −2টি চেয়ার।')],
 16: [('case-s16-supp-payment-discount.png', 1100, 702, 'Supplier Payment with a prompt payment discount, allocated to the invoice.', 'দ্রুত পরিশোধ ছাড়সহ Supplier Payment, ইনভয়েসে অ্যালোকেট করা।')],
 17: [('case-s17-supp-payment-usd.png', 1100, 683, 'Paying the US dollar invoice. The exchange difference is posted when it is allocated.', 'ডলারের ইনভয়েস পরিশোধ। অ্যালোকেশনের সময় বিনিময় পার্থক্য পোস্ট হয়।')],
 18: [('case-s18-work-order.png', 1100, 601, 'Work Order Entry for 90 desks, with labour and overhead.', 'শ্রম ও উপরিব্যয়সহ 90টি ডেস্কের Work Order Entry।')],
 20: [('case-s20-quotation.png', 1100, 960, 'Sales Quotation Entry. A quotation has no GL entry.', 'Sales Quotation Entry। কোটেশনের কোনো জিএল এন্ট্রি নেই।')],
 21: [('case-s21-sales-order.png', 1100, 966, 'Sales Order Entry made from the quotation.', 'কোটেশন থেকে তৈরি Sales Order Entry।')],
 22: [('case-s22-delivery.png', 1100, 761, 'Customer Delivery: stock goes out at average cost.', 'Customer Delivery: গড় খরচে মজুদ বের হয়।')],
 23: [('case-s23-invoice.png', 1100, 668, 'Invoicing the delivery.', 'ডেলিভারির ইনভয়েস করা।'),
      ('case-s23-invoice-gl.png', 900, 459, 'The invoice\'s GL view in FA: the same lines as the journal above.', 'FA-তে ইনভয়েসের জিএল ভিউ: উপরের জার্নালের হুবহু লাইনগুলো।')],
 24: [('case-s24-credit-note.png', 1100, 737, 'Customer Credit Note for the returned goods.', 'ফেরত পণ্যের Customer Credit Note।')],
 25: [('case-s25-customer-payment.png', 1100, 689, 'Customer Payment with a prompt payment discount.', 'দ্রুত পরিশোধ ছাড়সহ Customer Payment।')],
 26: [('case-s26-supp-invoice-gl.png', 1100, 871, 'Supplier Invoice with a GL line for advertising.', 'বিজ্ঞাপনের জিএল লাইনসহ Supplier Invoice।')],
 27: [('case-s27-cash-sale.png', 1100, 783, 'Direct Invoice paid in cash: the cash goes to petty cash.', 'নগদে পরিশোধিত Direct Invoice: টাকা যায় ক্ষুদ্র নগদ তহবিলে।')],
 28: [('case-s28-adjustment.png', 1100, 600, 'Inventory Adjustment for the damaged planks.', 'নষ্ট তক্তার Inventory Adjustment।')],
 29: [('case-s29-split-payment.png', 1100, 631, 'Bank Account Payment Entry split between loan and interest.', 'ঋণ ও সুদে ভাগ করা Bank Account Payment Entry।')],
 30: [('case-s30-prepaid.png', 1100, 607, 'Insurance paid in advance to the prepaid expenses account.', 'অগ্রিম বীমা প্রিপেইড খরচ হিসাবে পরিশোধ।')],
 31: [('case-s31-tax-inquiry.png', 1100, 485, 'Tax Inquiry for January to June, before paying the VAT.', 'ভ্যাট দেওয়ার আগে জানুয়ারি–জুনের Tax Inquiry।')],
 32: [('case-s32-transfer.png', 1100, 552, 'Inventory Location Transfer to the showroom. A transfer has no GL entry.', 'শোরুমে Inventory Location Transfer। স্থানান্তরের কোনো জিএল এন্ট্রি নেই।')],
 33: [('case-s33-direct-invoice.png', 1100, 899, 'Direct Invoice from the showroom.', 'শোরুম থেকে Direct Invoice।')],
 37: [('case-s37-payment-charge.png', 1100, 689, 'Customer Payment with a bank charge.', 'ব্যাংক চার্জসহ Customer Payment।')],
 39: [('case-s39-journal-bad-debt.png', 1100, 669, 'Journal Entry writing off the bad debt against the customer.', 'গ্রাহকের বিপরীতে কুঋণ বাদ দেওয়ার Journal Entry।')],
 43: [('case-s43-journal-accrual.png', 1100, 669, 'Journal Entry for the accrued December wages.', 'ডিসেম্বরের বকেয়া মজুরির Journal Entry।')],
 45: [('case-s45-depreciation.png', 1100, 371, 'Process Depreciation for the van.', 'ভ্যানের Process Depreciation।')],
}

REPORT_SHOTS = {
 'tb':        [('case-r-trial-balance.png', 1100, 1786, 'FA\'s Trial Balance for 2026 from the same data.', 'একই ডেটা থেকে FA-এর 2026 সালের Trial Balance।')],
 'pl':        [('case-r-profit-loss.png', 1100, 538, 'FA\'s Profit and Loss Drilldown for 2026.', 'FA-এর 2026 সালের Profit and Loss Drilldown।')],
 'bs':        [('case-r-balance-sheet.png', 1100, 538, 'FA\'s Balance Sheet Drilldown at 31 December 2026.', '31 ডিসেম্বর 2026-এ FA-এর Balance Sheet Drilldown।')],
 'customers': [('case-r-customer-inquiry.png', 1300, 591, 'Customer Transactions inquiry for the year.', 'বছরের Customer Transactions ইনকোয়ারি।')],
 'suppliers': [('case-r-supplier-inquiry.png', 1300, 591, 'Supplier Transactions inquiry for the year.', 'বছরের Supplier Transactions ইনকোয়ারি।')],
 'stock':     [('case-r-stock-status-desk.png', 1100, 262, 'Inventory Item Status for desks, by location.', 'লোকেশন অনুযায়ী ডেস্কের Inventory Item Status।')],
 'bank':      [('case-r-bank-inquiry.png', 1300, 818, 'Bank Account Inquiry for the current account.', 'চলতি হিসাবের Bank Account Inquiry।')],
 'tax':       [('case-r-tax-inquiry.png', 1100, 485, 'Tax Inquiry for the whole year.', 'পুরো বছরের Tax Inquiry।')],
 'assets':    [('case-r-fixed-assets.png', 1300, 330, 'Fixed Assets Inquiry for the van.', 'ভ্যানের Fixed Assets Inquiry।')],
 'gl':        [('case-r-gl-1200.png', 1300, 721, 'GL Inquiry for accounts receivable (1200).', 'প্রাপ্য হিসাবের (1200) GL Inquiry।')],
}

from html import escape as _E

def figures(shots):
    out = []
    for f, w, h, en, bn in shots:
        src = 'assets/screens/' + f
        out.append(f'<figure class="shot"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{_E(en)}" width="{w}" height="{h}" loading="lazy"></a>'
                   f'<figcaption><span lang="en">{_E(en)}</span><span lang="bn">{_E(bn)}</span></figcaption></figure>')
    return '\n'.join(out)
