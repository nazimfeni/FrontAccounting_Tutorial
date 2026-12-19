# -*- coding: utf-8 -*-
from build import *

def sec(id_, title, body):
    if id_ in REPORT_SHOTS:
        body += '\n' + figures(REPORT_SHOTS[id_])
    return f'<section class="ch" id="{id_}">\n<h2>{bt(title)}</h2>\n{body}\n</section>\n'
def p(en, bn, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<p{c} lang="en">{en}</p><p{c} lang="bn">{bn}</p>\n'
def note(t_en, t_bn, en, bn, cls='note'):
    return f'<div class="{cls}"><b>{bi(t_en, t_bn)}</b><p lang="en">{en}</p><p lang="bn">{bn}</p></div>\n'
def rp(path_en):
    return f'<p class="fa-path">{bi("In FA:", "FA-তে:")} {M(path_en)}</p>\n'

TOC = [
 ('business', ('Meet Nodi Furniture', 'নদী ফার্নিচারের পরিচয়')),
 ('setup', ('Setup before the first entry', 'প্রথম এন্ট্রির আগে সেটআপ')),
 ('q1', ('Jan–Mar: steps 1–24', 'জানু–মার্চ: ধাপ 1–24')),
 ('q2', ('Apr–Jun: steps 25–29', 'এপ্রিল–জুন: ধাপ 25–29')),
 ('q3', ('Jul–Sep: steps 30–36', 'জুলাই–সেপ্ট: ধাপ 30–36')),
 ('q4', ('Oct–Dec: steps 37–41', 'অক্টো–ডিসে: ধাপ 37–41')),
 ('ye', ('Year-end: steps 42–45', 'বছর শেষ: ধাপ 42–45')),
 ('tb', ('Trial balance', 'রেওয়ামিল')),
 ('pl', ('Profit and loss', 'লাভ-ক্ষতি বিবরণী')),
 ('bs', ('Balance sheet', 'উদ্বৃত্তপত্র')),
 ('customers', ('Customers', 'গ্রাহক')),
 ('suppliers', ('Suppliers', 'সরবরাহকারী')),
 ('stock', ('Inventory', 'মজুদ')),
 ('bank', ('Bank and cash', 'ব্যাংক ও নগদ')),
 ('tax', ('VAT report', 'ভ্যাট রিপোর্ট')),
 ('assets', ('Fixed assets', 'স্থায়ী সম্পদ')),
 ('gl', ('General ledger', 'সাধারণ খতিয়ান')),
 ('closing', ('Closing the year', 'বছর বন্ধ করা')),
]
# check the step ranges in the TOC
rng = {c: [s['n'] for s in B.steps if s['ch'] == c] for c in CH}
assert (min(rng['q1']), max(rng['q1'])) == (1, 24), rng['q1']
assert (min(rng['q2']), max(rng['q2'])) == (25, 29)
assert (min(rng['q3']), max(rng['q3'])) == (30, 36)
assert (min(rng['q4']), max(rng['q4'])) == (37, 41)
assert (min(rng['ye']), max(rng['ye'])) == (42, 45)

sales_net = -bal['4010']
gross = sales_net - bal['4510'] - bal['5010']

# ------------------------------------------------------------ diagram
FLOW = '''<svg class="cyc" viewBox="0 0 640 300" role="img" aria-labelledby="cyc-t">
<title id="cyc-t">The business cycle of the story: capital and loan reach the bank, the bank pays for materials, materials become desks, desks are sold, customers pay into the bank, and the year closes with reports.</title>
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs>
<g class="ar" marker-end="url(#ah)">
<path d="M196 58 H262"/><path d="M420 58 H486"/><path d="M560 92 V196"/><path d="M486 236 H420"/><path d="M262 236 H196"/><path d="M80 196 V92"/>
</g>
<g class="nd">
<rect x="20" y="24" width="176" height="68" rx="14"/><rect x="262" y="24" width="158" height="68" rx="14" class="hl"/><rect x="486" y="24" width="140" height="68" rx="14"/>
<rect x="486" y="200" width="140" height="68" rx="14"/><rect x="262" y="200" width="158" height="68" rx="14"/><rect x="20" y="200" width="176" height="68" rx="14"/>
</g>
<g class="tx" text-anchor="middle">
<text x="108" y="52" lang="en">Capital + loan</text><text x="108" y="52" lang="bn">মূলধন + ঋণ</text><text x="108" y="74" class="s">steps 1–2</text>
<text x="341" y="52" lang="en">Bank</text><text x="341" y="52" lang="bn">ব্যাংক</text><text x="341" y="74" class="s">1060 · 1065</text>
<text x="556" y="52" lang="en">Buy</text><text x="556" y="52" lang="bn">ক্রয়</text><text x="556" y="74" class="s">steps 5–19</text>
<text x="556" y="228" lang="en">Make desks</text><text x="556" y="228" lang="bn">ডেস্ক তৈরি</text><text x="556" y="250" class="s">step 18</text>
<text x="341" y="228" lang="en">Sell</text><text x="341" y="228" lang="bn">বিক্রয়</text><text x="341" y="250" class="s">steps 20–38</text>
<text x="108" y="228" lang="en">Collect, then report</text><text x="108" y="228" lang="bn">আদায়, তারপর রিপোর্ট</text><text x="108" y="250" class="s">steps 25–45</text>
</g>
</svg>'''

# ------------------------------------------------------------ chapters
kind_rows = ''.join(
    f'<tr><td>{bt(k)}</td><td>' + ', '.join(f'<a href="#step-{n}">{n}</a>' for n in ns) + '</td></tr>' for k, ns in kinds.items())
kind_tbl = '<table class="stack"><thead><tr>' + th('Transaction type', 'লেনদেনের ধরন') + th('Steps', 'ধাপ') + '</tr></thead><tbody>' + kind_rows + '</tbody></table>'

business = (
 '<div class="ghead2">' +
 '<div>' +
 p('<strong>Nodi Furniture Ltd.</strong> is a new company in Dhaka. Its founder, Farhana Akter, makes wooden office desks in a small workshop in Tejgaon and buys office chairs to sell with them. Its first financial year runs from 1 January to 31 December 2026.',
   '<strong>নদী ফার্নিচার লিমিটেড</strong> ঢাকার একটি নতুন কোম্পানি। প্রতিষ্ঠাতা ফারহানা আক্তার তেজগাঁওয়ের একটি ছোট কারখানায় কাঠের অফিস ডেস্ক বানান, আর ডেস্কের সাথে বিক্রির জন্য অফিস চেয়ার কিনে আনেন। কোম্পানির প্রথম আর্থিক বছর 1 জানুয়ারি থেকে 31 ডিসেম্বর 2026।') +
 p(f'Follow the company through its year in <strong>{nsteps} steps</strong>. Each step tells what happened, names the FrontAccounting screen to use, and shows the exact GL entry FA writes. At the end, every report is built from those entries alone, so you can trace any figure back to the step that made it.',
   f'<strong>{nsteps}টি ধাপে</strong> কোম্পানির পুরো বছরটি দেখুন। প্রতিটি ধাপে কী ঘটল, FrontAccounting-এর কোন স্ক্রিন ব্যবহার করতে হবে, আর FA ঠিক কোন জিএল এন্ট্রি লেখে, তা দেখানো আছে। শেষে প্রতিটি রিপোর্ট শুধু ওই এন্ট্রিগুলো থেকেই তৈরি, তাই যেকোনো অঙ্ক তার ধাপ পর্যন্ত খুঁজে দেখতে পারবেন।') +
 '</div>' + FLOW + '</div>' +
 f'<ul class="facts"><li>{bi(f"{nsteps} steps", f"{nsteps}টি ধাপ")}</li><li>{bi(f"{len(kinds)} transaction types", f"{len(kinds)} ধরনের লেনদেন")}</li><li>{bi(f"{len(B.gl)} GL lines", f"{len(B.gl)}টি জিএল লাইন")}</li><li>{bi("12 reports", "12টি রিপোর্ট")}</li><li>{bi("Profit ৳" + P(profit), "মুনাফা ৳" + P(profit))}</li></ul>' +
 note('How to use this case study', 'এই কেস স্টাডি কীভাবে ব্যবহার করবেন',
      'Create a new company in FA with the default chart of accounts (en_US-new), do the setup below, then enter each step on its date. After each step, open <span class="m">Banking and General Ledger → Journal Inquiry</span> and compare FA\'s entry with the one shown here. Small differences in reference numbers are normal; the amounts and accounts should match.',
      'FA-তে ডিফল্ট হিসাব তালিকা (en_US-new) দিয়ে একটি নতুন কোম্পানি তৈরি করুন, নিচের সেটআপ করুন, তারপর প্রতিটি ধাপ তার তারিখে এন্ট্রি দিন। প্রতিটি ধাপের পর <span class="m">Banking and General Ledger → Journal Inquiry</span> খুলে FA-এর এন্ট্রি এখানে দেখানো এন্ট্রির সাথে মিলিয়ে নিন। রেফারেন্স নম্বরে সামান্য পার্থক্য স্বাভাবিক; অঙ্ক ও হিসাব মিলতে হবে।') +
 note('Tested in real FrontAccounting', 'আসল FrontAccounting-এ পরীক্ষিত',
      'Every step was entered in FrontAccounting 2.4.20, and the GL that FA wrote was compared with the entries on this page, step by step and account by account: they agree to the taka. The screenshots come from that company. One step (15) needed a workaround for a bug in 2.4.20; it is explained there.',
      'প্রতিটি ধাপ FrontAccounting 2.4.20-এ এন্ট্রি করা হয়েছে, আর FA যে জিএল লিখেছে তা এই পেজের এন্ট্রির সাথে ধাপে ধাপে ও হিসাব ধরে মেলানো হয়েছে: টাকায় টাকায় মিলে গেছে। স্ক্রিনশটগুলো সেই কোম্পানি থেকে নেওয়া। একটি ধাপে (15) 2.4.20-এর একটি বাগের কারণে বিকল্প পথ লেগেছে; সেখানে তা ব্যাখ্যা করা আছে।') +
 f'<h3>{bi("Every transaction type in the story", "গল্পে থাকা সব ধরনের লেনদেন")}</h3>\n' +
 p('Click a step number to jump to it.', 'যেকোনো ধাপে যেতে তার নম্বরে ক্লিক করুন।', 'small') +
 xbtn('business') + fold('Transaction types and their steps', 'লেনদেনের ধরন ও তাদের ধাপ', kind_tbl)
)

# setup tables
set_rows = [
 (('Home currency', 'মূল মুদ্রা'), ('BDT (Taka, ৳). Add USD with its exchange rates: ৳120 on 15 Jan, ৳122 on 20 Feb.', 'BDT (টাকা, ৳)। USD যোগ করুন ও তার বিনিময় হার দিন: 15 জানুয়ারি ৳120, 20 ফেব্রুয়ারি ৳122।'), 'Setup → Company Setup; Banking and General Ledger → Currencies, Exchange Rates'),
 (('Fiscal year', 'আর্থিক বছর'), ('1 Jan 2026 – 31 Dec 2026', '1 জানুয়ারি 2026 – 31 ডিসেম্বর 2026'), 'Setup → Fiscal Years'),
 (('VAT', 'ভ্যাট'), ('Tax type "VAT", 15%, sales and purchasing account 2150. Tax groups "VAT 15%" (Shipping Tax ticked) and "Tax Exempt".', 'ট্যাক্স টাইপ "VAT", 15%, বিক্রয় ও ক্রয় হিসাব 2150। ট্যাক্স গ্রুপ "VAT 15%" (Shipping Tax টিক দেওয়া) ও "Tax Exempt"।'), 'Setup → Taxes; Setup → Tax Groups'),
 (('New GL account', 'নতুন জিএল হিসাব'), ('1400 Prepaid Expenses, in the Current Assets group.', '1400 Prepaid Expenses, Current Assets গ্রুপে।'), 'Banking and General Ledger → GL Accounts'),
 (('Bank accounts', 'ব্যাংক হিসাব'), ('The default "Current account" (1060) and "Petty Cash account" (1065, type Cash). The default point of sale puts cash sales into Petty Cash.', 'ডিফল্ট "Current account" (1060) ও "Petty Cash account" (1065, Cash ধরন)। ডিফল্ট পয়েন্ট অব সেল নগদ বিক্রির টাকা ক্ষুদ্র নগদ তহবিলে রাখে।'), 'Banking and General Ledger → Bank Accounts; Setup → Points of Sale'),
 (('Locations', 'লোকেশন'), ('DEF Main warehouse (default) and SHOW Showroom.', 'DEF প্রধান গুদাম (ডিফল্ট) ও SHOW শোরুম।'), 'Items and Inventory → Inventory Locations'),
 (('Payment terms', 'পেমেন্ট শর্ত'), ('"30 days" for credit customers and suppliers, "Cash Only" for the walk-in customer.', 'বাকির গ্রাহক ও সরবরাহকারীর জন্য "30 days", খুচরা ক্রেতার জন্য "Cash Only"।'), 'Setup → Payment Terms'),
 (('Manufacturing', 'উৎপাদন'), ('Work centre "Workshop". Bill of materials for DESK: 4 × PLANK, 1 × HWKIT.', 'ওয়ার্ক সেন্টার "Workshop"। DESK-এর বিল অব ম্যাটেরিয়ালস: 4 × PLANK, 1 × HWKIT।'), 'Manufacturing → Work Centres, Bills Of Material'),
 (('Fixed assets', 'স্থায়ী সম্পদ'), ('Class "Vehicles"; category "Vehicles" with asset account 1840, depreciation cost account 5660, depreciation/disposal account 1845. Item VAN: straight line, 20% a year.', 'ক্লাস "Vehicles"; ক্যাটাগরি "Vehicles", সম্পদ হিসাব 1840, অবচয় খরচ হিসাব 5660, অবচয়/নিষ্পত্তি হিসাব 1845। আইটেম VAN: সরলরৈখিক, বছরে 20%।'), 'Fixed Assets → Fixed Assets Classes, Fixed Assets Categories, Fixed Assets'),
]
set_tbl = '<table class="stack"><thead><tr>' + th('What', 'কী') + th('Value', 'মান') + th('Where in FA', 'FA-তে কোথায়') + '</tr></thead><tbody>' + ''.join(
    f'<tr><td>{bt(a)}</td><td>{bt(b)}</td><td>{M(c)}</td></tr>' for a, b, c in set_rows) + '</tbody></table>'

cat_rows = [
 (('Raw materials', 'কাঁচামাল'), 'Purchased', '1520', '5010', '5040', '1530'),
 (('Finished goods', 'তৈরি পণ্য'), 'Manufactured', '1540', '5010', '5040', '1530'),
 (('Trading goods', 'ট্রেডিং পণ্য'), 'Purchased', '1510', '5010', '5040', '1530'),
 (('Services', 'সেবা'), 'Service', '–', '5010', '–', '–'),
]
cat_tbl = '<table class="stack"><thead><tr>' + th('Category', 'ক্যাটাগরি') + th('Item type', 'আইটেমের ধরন') + th('Sales', 'বিক্রয়') + th('Inventory', 'মজুদ') + th('COGS', 'বিক্রীত পণ্যের ব্যয়') + th('Adjustment', 'সমন্বয়') + th('WIP', 'চলমান উৎপাদন') + '</tr></thead><tbody>' + ''.join(
    f'<tr><td>{bt(c)}</td><td>{t}</td><td><code>4010</code></td><td><code>{i}</code></td><td><code>{g}</code></td><td><code>{a}</code></td><td><code>{w}</code></td></tr>' for c, t, i, g, a, w in cat_rows) + '</tbody></table>'

item_rows = []
for k, it in ITEMS.items():
    cost = {'PLANK': '1,500', 'HWKIT': 'US$5', 'DESK': '7,400', 'CHAIR': '3,000', 'INSTALL': '–', 'VAN': '600,000'}[k]
    price = f'{it["price"]:,}' if it['price'] else '–'
    item_rows.append(f'<tr><td><code>{k}</code></td><td>{bt((it["en"], it["bn"]))}</td><td>{bt(it["cat"])}</td><td>{bt(it["typ"])}</td><td class="dr">{price}</td><td class="dr">{cost}</td></tr>')
item_tbl = '<table class="stack"><thead><tr>' + th('Code', 'কোড') + th('Item', 'আইটেম') + th('Category', 'ক্যাটাগরি') + th('Type', 'ধরন') + th('Price ৳', 'বিক্রয়মূল্য ৳', 'dr') + th('Cost ৳', 'খরচ ৳', 'dr') + '</tr></thead><tbody>' + ''.join(item_rows) + '</tbody></table>'

cust_rows = ''.join(f'<tr><td>{bt((n, c["bn"]))}</td><td>{bt(c["terms"])}</td><td>{bt(c["tax"])}</td></tr>' for n, c in CUSTOMERS.items())
cust_tbl = '<table class="stack"><thead><tr>' + th('Customer', 'গ্রাহক') + th('Payment terms', 'পেমেন্ট শর্ত') + th('Tax group', 'ট্যাক্স গ্রুপ') + '</tr></thead><tbody>' + cust_rows + '</tbody></table>'
supp_rows = ''.join(f'<tr><td>{bt((n, c["bn"]))}</td><td>{bt(c["what"])}</td><td>{c["curr"]}</td><td>{bt(c["tax"])}</td></tr>' for n, c in SUPPLIERS.items())
supp_tbl = '<table class="stack"><thead><tr>' + th('Supplier', 'সরবরাহকারী') + th('Supplies', 'যা সরবরাহ করে') + th('Currency', 'মুদ্রা') + th('Tax group', 'ট্যাক্স গ্রুপ') + '</tr></thead><tbody>' + supp_rows + '</tbody></table>'

setup = (
 p('None of these settings writes a GL entry, but they decide which accounts every later entry uses. Account codes are those of FA\'s default chart (en_US-new); only 1400 is new.',
   'এই সেটিংসের কোনোটিই জিএল এন্ট্রি লেখে না, কিন্তু পরের প্রতিটি এন্ট্রি কোন হিসাবে যাবে তা এগুলোই ঠিক করে। হিসাব কোডগুলো FA-এর ডিফল্ট হিসাব তালিকার (en_US-new); শুধু 1400 নতুন।') +
 xbtn('setup') +
 fold('Company settings', 'কোম্পানির সেটিংস', set_tbl) +
 f'<h3>{bi("Item categories and their GL accounts", "আইটেম ক্যাটাগরি ও তাদের জিএল হিসাব")}</h3>\n' +
 p('Giving each kind of stock its own inventory account makes the balance sheet show raw materials, finished goods and trading goods separately.',
   'প্রতিটি ধরনের মজুদকে আলাদা মজুদ হিসাব দিলে উদ্বৃত্তপত্রে কাঁচামাল, তৈরি পণ্য ও ট্রেডিং পণ্য আলাদাভাবে দেখা যায়।') +
 fold('Item categories', 'আইটেম ক্যাটাগরি', cat_tbl) +
 f'<h3>{bi("Items", "আইটেম")}</h3>\n' + fold('Items', 'আইটেম', item_tbl) +
 f'<h3>{bi("Customers and suppliers", "গ্রাহক ও সরবরাহকারী")}</h3>\n' + fold('Customers', 'গ্রাহক', cust_tbl) + fold('Suppliers', 'সরবরাহকারী', supp_tbl)
)

chapters = ''
for cid, (title, intro) in CH.items():
    body = bt(intro, 'p', 'lead2') + xbtn(cid) + '\n'.join(step_html(s) for s in B.steps if s['ch'] == cid)
    chapters += sec(cid, title, body)

# ------------------------------------------------------------ reports
rep = ''
rep += sec('tb', ('Trial balance', 'রেওয়ামিল'),
  p(f'The trial balance lists every account with its debits and credits for the year. Both sides total ৳{P(TBT[0])} in movements and ৳{P(TBT[2])} in balances, which proves every one of the {nglsteps} posting steps was balanced.',
    f'রেওয়ামিলে বছরের প্রতিটি হিসাবের ডেবিট ও ক্রেডিট দেখানো হয়। লেনদেনে দুই দিকের মোট ৳{P(TBT[0])} এবং জেরে ৳{P(TBT[2])}, যা প্রমাণ করে যে পোস্টিং থাকা {nglsteps}টি ধাপের প্রতিটিই ভারসাম্যপূর্ণ ছিল।') +
  rp('Banking and General Ledger → Trial Balance (or Reports and Analysis → General Ledger → Trial Balance)') +
  xbtn('tb') + fold('Trial balance, 1 Jan – 31 Dec 2026', 'রেওয়ামিল, 1 জানুয়ারি – 31 ডিসেম্বর 2026', tb) +
  note('Two balances that must be zero', 'যে দুটি জের শূন্য হতেই হবে',
       '1550 Goods Received Clearing is zero because every goods receipt was invoiced. 1530 Work In Progress is zero because the work order was finished and closed. A balance left in either one means a document is still open.',
       '1550 মাল গ্রহণ ক্লিয়ারিং শূন্য, কারণ প্রতিটি মাল গ্রহণের ইনভয়েস হয়েছে। 1530 চলমান উৎপাদন শূন্য, কারণ ওয়ার্ক অর্ডারটি শেষ হয়ে বন্ধ হয়েছে। এর যেকোনোটিতে জের থাকলে বুঝবেন কোনো ডকুমেন্ট এখনো খোলা।'))

rep += sec('pl', ('Profit and loss statement', 'লাভ-ক্ষতি বিবরণী'),
  p(f'Income less costs gives the year\'s result: a profit of <strong>৳{P(profit)}</strong>. Accounts that work against their class show as negative: the discounts given and the exchange loss reduce income, and the discount received reduces costs.',
    f'আয় থেকে ব্যয় বাদ দিলে বছরের ফল: <strong>৳{P(profit)}</strong> মুনাফা। যেসব হিসাব নিজের শ্রেণির উল্টো দিকে কাজ করে সেগুলো ঋণাত্মক দেখায়: প্রদত্ত ছাড় ও বিনিময় ক্ষতি আয় কমায়, আর প্রাপ্ত বাট্টা ব্যয় কমায়।') +
  rp('Reports and Analysis → General Ledger → Profit and Loss Statement') +
  xbtn('pl') + fold('Profit and loss, 1 Jan – 31 Dec 2026', 'লাভ-ক্ষতি, 1 জানুয়ারি – 31 ডিসেম্বর 2026', plt) +
  note('Reading the numbers', 'অঙ্কগুলো যেভাবে পড়বেন',
       f'Sales of ৳{P(sales_net)} less discounts of ৳{P(bal["4510"])} and cost of goods sold of ৳{P(bal["5010"])} leave a gross profit of ৳{P(gross)}. The biggest overheads are wages (৳{P(bal["5410"])} after ৳45,000 was moved into the cost of the desks), rent, depreciation and the bad debt.',
       f'৳{P(sales_net)} বিক্রয় থেকে ৳{P(bal["4510"])} ছাড় ও ৳{P(bal["5010"])} বিক্রীত পণ্যের ব্যয় বাদ দিলে মোট মুনাফা ৳{P(gross)}। সবচেয়ে বড় খরচগুলো হলো বেতন (৳45,000 ডেস্কের খরচে সরানোর পর ৳{P(bal["5410"])}), ভাড়া, অবচয় ও কুঋণ।'))

rep += sec('bs', ('Balance sheet', 'উদ্বৃত্তপত্র'),
  p(f'At 31 December, assets of <strong>৳{P(TA)}</strong> equal liabilities of ৳{P(TL)} plus equity of ৳{P(TE + profit)}. Until the year is closed, FA shows the year\'s profit as a separate line, Calculated Return.',
    f'31 ডিসেম্বরে মোট সম্পদ <strong>৳{P(TA)}</strong>, যা ৳{P(TL)} দায় ও ৳{P(TE + profit)} মালিকানা স্বত্বের যোগফলের সমান। বছর বন্ধ না হওয়া পর্যন্ত FA বছরের মুনাফা আলাদা লাইনে, Calculated Return হিসেবে দেখায়।') +
  rp('Reports and Analysis → General Ledger → Balance Sheet') +
  xbtn('bs') + fold('Balance sheet at 31 Dec 2026', 'উদ্বৃত্তপত্র, 31 ডিসেম্বর 2026', bst) +
  note('Where each balance came from', 'প্রতিটি জের কোথা থেকে এল',
       f'Receivables of ৳{P(bal["1200"])} are what Green Office still owes on its September invoice. VAT of ৳{P(-bal["2150"])} is the July–December VAT, due in January. Prepaid Expenses of ৳30,000 is the insurance for January–June 2027. The van shows at cost less depreciation: ৳600,000 − ৳{P(DEPR)}.',
       f'৳{P(bal["1200"])} প্রাপ্য হলো সেপ্টেম্বরের ইনভয়েসে গ্রিন অফিসের বাকি দেনা। ৳{P(-bal["2150"])} ভ্যাট হলো জুলাই–ডিসেম্বরের ভ্যাট, যা জানুয়ারিতে দিতে হবে। ৳30,000 অগ্রিম খরচ হলো জানুয়ারি–জুন 2027-এর বীমা। ভ্যান দেখানো হয় খরচ বাদ অবচয়ে: ৳600,000 − ৳{P(DEPR)}।'))

def party_details(det, gid):
    out = []
    for n, bn, tbl, run in det:
        out.append(f'<details class="glacct"><summary><span>{bt((n, bn))}</span><span class="gb">{money(run, False)}</span></summary><div class="scroll">{tbl}</div></details>')
    return f'<div id="{gid}">' + '\n'.join(out) + '</div>'

rep += sec('customers', ('Customers: balances and ageing', 'গ্রাহক: বকেয়া ও বয়সভিত্তিক বিশ্লেষণ'),
  p(f'The customer balances add up to ৳{P(CT[2])}, the same as account 1200 in the trial balance. That match is the first thing to check at any month end.',
    f'গ্রাহকদের বকেয়ার যোগফল ৳{P(CT[2])}, যা রেওয়ামিলের 1200 হিসাবের সমান। যেকোনো মাস শেষে প্রথমেই এই মিলটি যাচাই করুন।') +
  rp('Reports and Analysis → Customer → Customer Balances; Aged Customer Analysis') +
  xbtn('customers') +
  fold('Customer balances at 31 Dec 2026', 'গ্রাহকের বকেয়া, 31 ডিসেম্বর 2026', c_bal) +
  p('The ageing report sorts what is still unpaid by how far past its due date it is. Payments and credits are matched to the oldest invoices first.',
    'বয়সভিত্তিক রিপোর্টে বাকি টাকা নির্ধারিত তারিখ থেকে কত দিন পেরিয়েছে, সে অনুযায়ী সাজানো হয়। পেমেন্ট ও ক্রেডিট আগে সবচেয়ে পুরোনো ইনভয়েসের সাথে মেলানো হয়।') +
  fold('Aged customer analysis at 31 Dec 2026', 'গ্রাহকের বয়সভিত্তিক বিশ্লেষণ, 31 ডিসেম্বর 2026', c_age) +
  '<h3>' + bi("Each customer\'s transactions", "প্রতিটি গ্রাহকের লেনদেন") + '</h3>\n' +
  p('Click a customer to see their statement.', 'বিবরণী দেখতে কোনো গ্রাহকে ক্লিক করুন।', 'small') +
  party_details(c_det, 'cust-list'))

rep += sec('suppliers', ('Suppliers: balances and ageing', 'সরবরাহকারী: বকেয়া ও বয়সভিত্তিক বিশ্লেষণ'),
  p(f'Nodi owes ৳{P(ST[2])} to two suppliers, matching account 2100. Both bills are more than 60 days past due, a sign to pay them soon. Shenzhen\'s balance is zero in dollars and in taka, because the exchange difference was posted when the payment was allocated.',
    f'নদীর দুই সরবরাহকারীর কাছে দেনা ৳{P(ST[2])}, যা 2100 হিসাবের সমান। দুটি বিলই নির্ধারিত তারিখের 60 দিনের বেশি পেরিয়েছে, যা দ্রুত পরিশোধের সংকেত। শেনজেনের বকেয়া ডলার ও টাকা দুটোতেই শূন্য, কারণ পেমেন্ট অ্যালোকেট করার সময় বিনিময় পার্থক্য পোস্ট হয়েছে।') +
  rp('Reports and Analysis → Supplier → Supplier Balances; Aged Supplier Analyses') +
  xbtn('suppliers') +
  fold('Supplier balances at 31 Dec 2026 (positive = Nodi owes)', 'সরবরাহকারীর বকেয়া, 31 ডিসেম্বর 2026 (ধনাত্মক = নদীর দেনা)', s_bal) +
  fold('Aged supplier analysis at 31 Dec 2026', 'সরবরাহকারীর বয়সভিত্তিক বিশ্লেষণ, 31 ডিসেম্বর 2026', s_age) +
  '<h3>' + bi("Each supplier\'s transactions", "প্রতিটি সরবরাহকারীর লেনদেন") + '</h3>\n' +
  p('Click a supplier to see their statement.', 'বিবরণী দেখতে কোনো সরবরাহকারীতে ক্লিক করুন।', 'small') +
  party_details(s_det, 'supp-list'))

rep += sec('stock', ('Inventory valuation and movements', 'মজুদ মূল্যায়ন ও চলাচল'),
  p(f'Stock on hand is worth ৳{P(INVT)} at average cost. Each category total equals its GL inventory account: trading goods ৳{P(bal["1510"])} (1510), raw materials ৳{P(bal["1520"])} (1520), finished goods ৳{P(bal["1540"])} (1540). The van is a fixed asset, so it appears in the fixed assets report instead.',
    f'হাতে থাকা মজুদের গড় খরচে মূল্য ৳{P(INVT)}। প্রতিটি ক্যাটাগরির মোট তার জিএল মজুদ হিসাবের সমান: ট্রেডিং পণ্য ৳{P(bal["1510"])} (1510), কাঁচামাল ৳{P(bal["1520"])} (1520), তৈরি পণ্য ৳{P(bal["1540"])} (1540)। ভ্যান স্থায়ী সম্পদ, তাই সেটি স্থায়ী সম্পদ রিপোর্টে আছে।') +
  rp('Reports and Analysis → Inventory → Inventory Valuation Report; Items and Inventory → Inventory Item Status') +
  xbtn('stock') +
  fold('Inventory valuation at 31 Dec 2026', 'মজুদ মূল্যায়ন, 31 ডিসেম্বর 2026', valt) +
  fold('Quantity on hand by location', 'লোকেশনভিত্তিক হাতে থাকা পরিমাণ', loct) +
  fold('All stock movements', 'সব মজুদ চলাচল', movt, open_=False))

rep += sec('bank', ('Bank and cash statements', 'ব্যাংক ও নগদের বিবরণী'),
  p(f'The current account ends the year at ৳{P(B1)} and petty cash at ৳{P(B2)}. Before closing, compare the first figure with the bank\'s own statement.',
    f'বছর শেষে চলতি হিসাবে আছে ৳{P(B1)} আর ক্ষুদ্র নগদ তহবিলে ৳{P(B2)}। বছর বন্ধের আগে প্রথম অঙ্কটি ব্যাংকের নিজস্ব স্টেটমেন্টের সাথে মিলিয়ে নিন।') +
  rp('Reports and Analysis → Banking → Bank Statement; Banking and General Ledger → Bank Account Inquiry') +
  xbtn('bank') +
  fold('Current account (1060)', 'চলতি হিসাব (1060)', bank1) +
  fold('Petty cash (1065)', 'ক্ষুদ্র নগদ তহবিল (1065)', bank2))

rep += sec('tax', ('VAT report', 'ভ্যাট রিপোর্ট'),
  p(f'Output VAT of ৳{P(OT)} was charged on sales and input VAT of ৳{P(IT)} was paid on purchases. Of the difference, ৳{P(PAID)} was paid in July; ৳{P(OT - IT - PAID)} is still owed and is the balance of account 2150.',
    f'বিক্রয়ে ৳{P(OT)} আউটপুট ভ্যাট আদায় হয়েছে আর ক্রয়ে ৳{P(IT)} ইনপুট ভ্যাট দেওয়া হয়েছে। পার্থক্যের মধ্যে ৳{P(PAID)} জুলাইয়ে পরিশোধ হয়েছে; ৳{P(OT - IT - PAID)} এখনো বকেয়া, যা 2150 হিসাবের জের।') +
  rp('Reports and Analysis → General Ledger → Tax Report; Banking and General Ledger → Tax Inquiry') +
  xbtn('tax') +
  fold('VAT summary for 2026', 'ভ্যাট সারসংক্ষেপ 2026', taxsum) +
  fold('VAT details', 'ভ্যাটের বিস্তারিত', taxdet))

fa_tbl = ('<table class="rpt"><thead><tr>' + th('Asset', 'সম্পদ') + th('Purchased', 'ক্রয়') + th('Cost ৳', 'খরচ ৳', 'dr') + th('Depreciation ৳', 'অবচয় ৳', 'dr') + th('Book value ৳', 'বইমূল্য ৳', 'dr') + '</tr></thead><tbody>'
          f'<tr><td><code>VAN</code> {bt(("Delivery van", "ডেলিভারি ভ্যান"))}</td><td>{d("2026-01-31")}</td>{tdn(ASSET_COST)}{tdn(DEPR)}{tdn(ASSET_COST - DEPR)}</tr></tbody></table>')
rep += sec('assets', ('Fixed assets valuation', 'স্থায়ী সম্পদ মূল্যায়ন'),
  p(f'The van cost ৳{P(ASSET_COST)}; eleven months of depreciation leave a book value of ৳{P(ASSET_COST - DEPR)}, the same as 1840 less 1845 on the balance sheet.',
    f'ভ্যানের খরচ ৳{P(ASSET_COST)}; এগারো মাসের অবচয়ের পর বইমূল্য ৳{P(ASSET_COST - DEPR)}, যা উদ্বৃত্তপত্রে 1840 বাদ 1845-এর সমান।') +
  rp('Reports and Analysis → Fixed Assets → Fixed Assets Valuation') +
  xbtn('assets') + fold('Fixed assets at 31 Dec 2026', 'স্থায়ী সম্পদ, 31 ডিসেম্বর 2026', fa_tbl) +
  note('Selling or scrapping the van later', 'পরে ভ্যান বিক্রি বা বাতিল করলে',
       'Use <span class="m">Fixed Assets → Fixed Assets Sale</span> to sell it, or <span class="m">Fixed Assets Disposal</span> to scrap it. FA removes the cost and the accumulated depreciation, and books the difference as a gain or loss.',
       'বিক্রি করতে <span class="m">Fixed Assets → Fixed Assets Sale</span>, আর বাতিল করতে <span class="m">Fixed Assets Disposal</span> ব্যবহার করুন। FA খরচ ও পুঞ্জীভূত অবচয় দুটোই সরিয়ে দেয় এবং পার্থক্যটি লাভ বা ক্ষতি হিসেবে বুক করে।'))

rep += sec('gl', ('General ledger: every account, line by line', 'সাধারণ খতিয়ান: প্রতিটি হিসাব, লাইন ধরে'),
  p(f'This is the GL Account Transactions report for all {len(used)} accounts the story used. Click an account to see every line posted to it, with a link to the step. The figure on the right is the closing balance: positive is a debit, negative is a credit.',
    f'গল্পে ব্যবহৃত {len(used)}টি হিসাবের GL Account Transactions রিপোর্ট এটি। কোনো হিসাবে ক্লিক করলে তাতে পোস্ট হওয়া প্রতিটি লাইন, ধাপের লিংকসহ দেখা যাবে। ডানের অঙ্কটি সমাপনী জের: ধনাত্মক মানে ডেবিট, ঋণাত্মক মানে ক্রেডিট।') +
  rp('Reports and Analysis → General Ledger → GL Account Transactions; Banking and General Ledger → GL Inquiry') +
  xbtn('gl-list', False) + f'<div id="gl-list">{glh}</div>')

close_j = dict(doc=('Journal Entry (Closing Year)', 'জার্নাল এন্ট্রি (Closing Year)'), lines=[('9990', profit), ('3590', -profit)])
eq_tbl = ('<table class="rpt"><thead><tr>' + th('Equity after closing', 'বন্ধের পর মালিকানা স্বত্ব') + th('Amount ৳', 'টাকা ৳', 'dr') + '</tr></thead><tbody>'
          f'<tr><td><code>3350</code> {acct_name("3350")}</td>{tdn(-bal["3350"])}</tr><tr><td><code>3590</code> {acct_name("3590")}</td>{tdn(profit)}</tr></tbody>'
          f'<tfoot><tr><td>{bi("Total equity", "মোট মালিকানা স্বত্ব")}</td>{tdn(-bal["3350"] + profit)}</tr></tfoot></table>')
rep += sec('closing', ('Closing the year', 'বছর বন্ধ করা'),
  p('When the reports are checked and the bank is reconciled, close 2026. First add the 2027 fiscal year, then mark 2026 as closed.',
    'রিপোর্টগুলো যাচাই আর ব্যাংক মেলানো হলে 2026 বন্ধ করুন। আগে 2027 আর্থিক বছর যোগ করুন, তারপর 2026-কে বন্ধ (closed) চিহ্নিত করুন।') +
  rp('Setup → Fiscal Years → edit 2026 → Is Closed: Yes') +
  p(f'FA then writes one journal entry dated 31 December. It credits the year\'s profit of ৳{P(profit)} to Retained Earnings (3590), the account set in System and General GL Setup. The matching debit goes to Year Profit/Loss (9990), so the income and cost accounts of 2026 net to zero.',
    f'তখন FA 31 ডিসেম্বর তারিখে একটি জার্নাল এন্ট্রি লেখে। এটি বছরের ৳{P(profit)} মুনাফা সংরক্ষিত আয়ে (3590) ক্রেডিট করে, যা System and General GL Setup-এ ঠিক করা হিসাব। এর বিপরীতে ডেবিট যায় Year Profit/Loss-এ (9990), ফলে 2026-এর আয় ও ব্যয়ের হিসাবগুলোর নিট শূন্য হয়।') +
  xbtn('closing') +
  f'<details class="fold tbl" open><summary>{bi("GL entry: Journal Entry (Closing Year)", "জিএল এন্ট্রি: জার্নাল এন্ট্রি (Closing Year)")}</summary><div class="scroll">{journal_table(close_j)}</div></details>' +
  fold('Equity after closing', 'বন্ধের পর মালিকানা স্বত্ব', eq_tbl) +
  note('Before you close', 'বন্ধ করার আগে',
       'Closing locks 2026: no one can post into it any more. Check first that the trial balance, the customer and supplier balances, the inventory value and the bank balances all agree with the figures above, and take a backup in <span class="m">Setup → Backup and Restore</span>.',
       'বন্ধ করলে 2026 লক হয়ে যায়: এতে আর কেউ পোস্ট করতে পারবে না। আগে যাচাই করুন যে রেওয়ামিল, গ্রাহক ও সরবরাহকারীর বকেয়া, মজুদ মূল্য আর ব্যাংক জের উপরের অঙ্কগুলোর সাথে মিলছে, এবং <span class="m">Setup → Backup and Restore</span>-এ একটি ব্যাকআপ নিন।', 'warn') +
  note('Next year', 'পরের বছর',
       'On 1 January 2027 the balance sheet carries forward: bank ৳' + P(B1) + ', stock ৳' + P(INVT) + ', Green Office still owes ৳' + P(bal['1200']) + ', and the December salaries and the VAT are waiting to be paid. The income and cost accounts start again from zero.',
       '1 জানুয়ারি 2027-এ উদ্বৃত্তপত্রের জের পরের বছরে যায়: ব্যাংক ৳' + P(B1) + ', মজুদ ৳' + P(INVT) + ', গ্রিন অফিসের কাছে পাওনা ৳' + P(bal['1200']) + ', আর ডিসেম্বরের বেতন ও ভ্যাট পরিশোধের অপেক্ষায়। আয় ও ব্যয়ের হিসাবগুলো আবার শূন্য থেকে শুরু হয়।'))

# ------------------------------------------------------------ page
toc = '\n'.join(f'  <a href="#{i}">{bt(t)}</a>' for i, t in TOC)
head = open(os.path.join(HERE, 'head.html'), encoding='utf-8').read()
html = head + f'''
<section class="band" style="background:var(--bg2)">
  <div class="wrap">
    <p class="kicker">{bi("Case study", "কেস স্টাডি")}</p>
    <h1>{bi("One year at Nodi Furniture, step by step", "নদী ফার্নিচারের এক বছর, ধাপে ধাপে")}</h1>
    <p class="lead" lang="en">A small furniture maker in Dhaka runs its first year in FrontAccounting: {nsteps} dated transactions, every journal entry FA writes, and the full set of year-end reports built from them.</p>
    <p class="lead" lang="bn">ঢাকার একটি ছোট ফার্নিচার কোম্পানি FrontAccounting-এ তার প্রথম বছর চালায়: তারিখসহ {nsteps}টি লেনদেন, FA-এর লেখা প্রতিটি জার্নাল এন্ট্রি, আর সেগুলো থেকে তৈরি বছর শেষের সব রিপোর্ট।</p>
    <p class="small" lang="en">The company, people and figures are invented for teaching. Postings follow FrontAccounting 2.4.20; menu names are shown in English, as they appear in the program.</p>
    <p class="small" lang="bn">কোম্পানি, ব্যক্তি ও অঙ্কগুলো শেখানোর জন্য কাল্পনিক। পোস্টিং FrontAccounting 2.4.20 অনুযায়ী; মেনুর নাম প্রোগ্রামে যেমন আছে তেমনই ইংরেজিতে।</p>
  </div>
</section>

<div class="doc">
<nav class="toc" aria-label="Chapters">
  <p><span lang="en">Chapters</span><span lang="bn">অধ্যায়সমূহ</span></p>
{toc}
</nav>

<article>
{sec('business', ('Meet Nodi Furniture', 'নদী ফার্নিচারের পরিচয়'), business)}
{sec('setup', ('Setup before the first entry', 'প্রথম এন্ট্রির আগে সেটআপ'), setup)}
{chapters}
{rep}
</article>
</div>
''' + open(os.path.join(HERE, 'foot.html'), encoding='utf-8').read()
open(OUT, 'w', encoding='utf-8', newline='\n').write(html)
print('written', OUT, len(html))
