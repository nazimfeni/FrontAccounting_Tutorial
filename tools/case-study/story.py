# -*- coding: utf-8 -*-
from model import *

C = lambda n: 'C:' + n
S = lambda n: 'S:' + n

def step(date, ch, kind, title, story, path, note=None, nogl=None):
    return B.step(date=date, ch=ch, kind=kind, title=title, story=story, path=path, note=note, nogl=nogl)

# ======================================================== Q1
st = step('2026-01-01', 'q1', ('Bank deposit', 'ব্যাংক জমা'),
  ('Farhana invests the starting capital', 'ফারহানা শুরুর মূলধন বিনিয়োগ করলেন'),
  ('Farhana Akter opens Nodi Furniture Ltd. and puts ৳2,000,000 of her savings into the company\'s current account at the bank, in exchange for shares.',
   'ফারহানা আক্তার নদী ফার্নিচার লিমিটেড শুরু করলেন। শেয়ারের বিনিময়ে নিজের সঞ্চয় থেকে ৳2,000,000 কোম্পানির ব্যাংকের চলতি হিসাবে জমা দিলেন।'),
  'Banking and General Ledger → Deposits',
  ('Money comes into the bank (an asset grows: debit). The source is the owner, so share capital grows (credit).',
   'ব্যাংকে টাকা এল, সম্পদ বাড়ল তাই ডেবিট। উৎস মালিক, তাই শেয়ার মূলধন বাড়ল, ক্রেডিট।'))
J(st, 'Bank Deposit', 'ব্যাংক জমা', [('1060', 2000000), ('3350', -2000000)])

st = step('2026-01-02', 'q1', ('Bank deposit', 'ব্যাংক জমা'),
  ('A bank loan arrives', 'ব্যাংক ঋণ পাওয়া গেল'),
  ('The bank lends the company ৳1,000,000 for five years. The money lands in the current account.',
   'ব্যাংক কোম্পানিকে পাঁচ বছরের জন্য ৳1,000,000 ঋণ দিল। টাকা চলতি হিসাবে জমা হলো।'),
  'Banking and General Ledger → Deposits',
  ('A loan repayable after more than a year is a long-term liability.',
   'এক বছরের বেশি সময় পরে পরিশোধযোগ্য ঋণ দীর্ঘমেয়াদি দায়।'))
J(st, 'Bank Deposit', 'ব্যাংক জমা', [('1060', 1000000), ('2620', -1000000)])

st = step('2026-01-02', 'q1', ('Bank payment', 'ব্যাংক পেমেন্ট'),
  ('Rent for the whole year', 'পুরো বছরের ভাড়া'),
  ('The landlord of the workshop in Tejgaon asks for the full year\'s rent in advance: 12 × ৳10,000 = ৳120,000.',
   'তেজগাঁওয়ের কারখানার মালিক পুরো বছরের ভাড়া অগ্রিম চাইলেন: 12 × ৳10,000 = ৳120,000।'),
  'Banking and General Ledger → Payments',
  ('The rent covers this year only, so it is an expense of this year. If it had covered next year too, that part would go to Prepaid Expenses (see steps 30 and 44).',
   'ভাড়াটি শুধু এই বছরের, তাই এটি এই বছরের খরচ। পরের বছরের অংশ থাকলে সেটি অগ্রিম পরিশোধিত খরচে যেত (ধাপ 30 ও 44 দেখুন)।'))
J(st, 'Bank Payment', 'ব্যাংক পেমেন্ট', [('5760', 120000), ('1060', -120000)])

st = step('2026-01-03', 'q1', ('Bank transfer', 'ব্যাংক ট্রান্সফার'),
  ('Cash for the petty cash box', 'ক্ষুদ্র নগদ তহবিলে টাকা'),
  ('The office needs cash for small purchases. ৳20,000 moves from the bank to the petty cash box. The bank charges ৳50 for the withdrawal.',
   'ছোটখাটো কেনাকাটার জন্য অফিসে নগদ টাকা দরকার। ব্যাংক থেকে ৳20,000 ক্ষুদ্র নগদ তহবিলে গেল। উত্তোলনের জন্য ব্যাংক ৳50 চার্জ কাটল।'),
  'Banking and General Ledger → Bank Account Transfers',
  ('Both sides are company money, so a transfer is not income or expense. Only the ৳50 charge is an expense: FA posts it to the bank charge account set on the bank account.',
   'দুই দিকেই কোম্পানির টাকা, তাই ট্রান্সফার আয় বা খরচ নয়। শুধু ৳50 চার্জটি খরচ: FA এটি ব্যাংক হিসাবে ঠিক করা ব্যাংক চার্জ হিসাবে পোস্ট করে।'))
J(st, 'Funds Transfer', 'ফান্ড ট্রান্সফার', [('1060', -20050), ('5690', 50), ('1065', 20000)])

st = step('2026-01-08', 'q1', ('Purchase order', 'ক্রয় আদেশ'),
  ('Order teak planks', 'সেগুন তক্তার অর্ডার'),
  ('Farhana orders 400 teak planks at ৳1,500 each (৳600,000) from Sylhet Timber. The timber is VAT-exempt.',
   'ফারহানা সিলেট টিম্বার থেকে প্রতিটি ৳1,500 দরে 400টি সেগুন তক্তা (৳600,000) অর্ডার করলেন। কাঠ ভ্যাটমুক্ত।'),
  'Purchases → Purchase Order Entry', None,
  nogl=('An order is only a promise. Nothing has changed hands yet, so FA writes no GL entry.',
        'অর্ডার শুধু একটি প্রতিশ্রুতি। কিছুই হাতবদল হয়নি, তাই FA কোনো জিএল এন্ট্রি দেয় না।'))

st = step('2026-01-10', 'q1', ('Goods received (GRN)', 'মাল গ্রহণ (GRN)'),
  ('The planks arrive', 'তক্তা এসে পৌঁছাল'),
  ('All 400 planks arrive at the main warehouse. The storekeeper receives them against the purchase order.',
   'সব 400টি তক্তা প্রধান গুদামে পৌঁছাল। স্টোরকিপার ক্রয় আদেশের বিপরীতে মাল গ্রহণ করলেন।'),
  'Purchases → Outstanding Purchase Orders Maintenance → Receive',
  ('Stock is now ours, but the bill has not come. FA debits inventory and credits the GRN clearing account, which waits for the supplier invoice.',
   'মাল এখন আমাদের, কিন্তু বিল আসেনি। FA মজুদ ডেবিট করে আর জিআরএন ক্লিয়ারিং হিসাব ক্রেডিট করে, যা সরবরাহকারীর ইনভয়েসের অপেক্ষায় থাকে।'))
MOVE(st, 'PLANK', 'DEF', 400, 1500)
J(st, 'Purchase Order Delivery', 'মাল গ্রহণ', [('1520', 600000, None, '400 × Teak plank', '400 × সেগুন তক্তা'), ('1550', -600000)])

st = step('2026-01-12', 'q1', ('Supplier invoice', 'সরবরাহকারীর ইনভয়েস'),
  ('Sylhet Timber\'s bill', 'সিলেট টিম্বারের বিল'),
  ('Sylhet Timber sends its invoice for ৳600,000, payable in 30 days.',
   'সিলেট টিম্বার ৳600,000-এর ইনভয়েস পাঠাল, 30 দিনের মধ্যে পরিশোধযোগ্য।'),
  'Purchases → Supplier Invoices',
  ('The invoice clears the GRN clearing account and creates the debt to the supplier.',
   'ইনভয়েস জিআরএন ক্লিয়ারিং হিসাব শূন্য করে এবং সরবরাহকারীর কাছে দেনা তৈরি করে।'))
J(st, 'Supplier Invoice', 'সরবরাহকারীর ইনভয়েস', [('1550', 600000), ('2100', -600000, S('Sylhet Timber'))])

st = step('2026-01-15', 'q1', ('Direct supplier invoice, foreign currency', 'সরাসরি সরবরাহকারী ইনভয়েস, বৈদেশিক মুদ্রা'),
  ('Import hardware kits in US dollars', 'মার্কিন ডলারে হার্ডওয়্যার কিট আমদানি'),
  ('100 hardware kits arrive from Shenzhen Hardware Co. at US$5 each, US$500 in total. The bill comes with the goods. The exchange rate entered for today is ৳120 per US$, so the goods cost ৳60,000.',
   'শেনজেন হার্ডওয়্যার কো. থেকে প্রতিটি US$5 দরে 100টি হার্ডওয়্যার কিট এল, মোট US$500। বিল মালের সাথেই এসেছে। আজকের বিনিময় হার ৳120 প্রতি ডলার, তাই মালের দাম ৳60,000।'),
  'Purchases → Direct Supplier Invoice',
  ('A direct invoice receives the goods and books the bill in one screen, so FA writes two documents. Enter the day\'s rate first in Banking and General Ledger → Exchange Rates.',
   'সরাসরি ইনভয়েস এক স্ক্রিনেই মাল গ্রহণ ও বিল দুটোই করে, তাই FA দুটি ডকুমেন্ট লেখে। আগে Banking and General Ledger → Exchange Rates-এ দিনের হার দিন।'))
MOVE(st, 'HWKIT', 'DEF', 100, 600)
J(st, 'Purchase Order Delivery', 'মাল গ্রহণ', [('1520', 60000, None, '100 × Hardware kit @ US$5 × 120', '100 × হার্ডওয়্যার কিট @ US$5 × 120'), ('1550', -60000)])
J(st, 'Supplier Invoice', 'সরবরাহকারীর ইনভয়েস', [('1550', 60000), ('2100', -60000, S('Shenzhen Hardware Co.'), 'US$500 × 120', 'US$500 × 120')])

st = step('2026-01-20', 'q1', ('Petty cash payment', 'ক্ষুদ্র নগদ থেকে পেমেন্ট'),
  ('Stationery from petty cash', 'ক্ষুদ্র নগদ থেকে স্টেশনারি'),
  ('The office buys paper, files and printer ink for ৳3,000 in cash.',
   'অফিস নগদ ৳3,000 দিয়ে কাগজ, ফাইল ও প্রিন্টারের কালি কিনল।'),
  'Banking and General Ledger → Payments (from: Petty Cash account)',
  ('Petty cash is set up in FA as a bank account of type Cash, so it uses the same Payments screen.',
   'FA-তে ক্ষুদ্র নগদ তহবিল Cash ধরনের একটি ব্যাংক হিসাব, তাই একই Payments স্ক্রিন ব্যবহার হয়।'))
J(st, 'Bank Payment', 'ব্যাংক পেমেন্ট', [('5700', 3000), ('1065', -3000)])

st = step('2026-01-31', 'q1', ('Fixed asset purchase', 'স্থায়ী সম্পদ ক্রয়'),
  ('A delivery van', 'একটি ডেলিভারি ভ্যান'),
  ('The company buys a delivery van from Uttara Motors for ৳600,000. The van is set up as a fixed asset with straight-line depreciation at 20% a year.',
   'কোম্পানি উত্তরা মোটরস থেকে ৳600,000 দিয়ে একটি ডেলিভারি ভ্যান কিনল। ভ্যানটিকে বছরে 20% সরলরৈখিক অবচয়সহ স্থায়ী সম্পদ হিসেবে সেটআপ করা হলো।'),
  'Fixed Assets → Fixed Assets Purchase',
  ('A fixed asset is an item of type Fixed Asset. Its category sets three accounts: the asset account (1840), the depreciation cost account (5660) and the depreciation/disposal account (1845).',
   'স্থায়ী সম্পদ হলো Fixed Asset ধরনের একটি আইটেম। এর ক্যাটাগরিতে তিনটি হিসাব থাকে: সম্পদ হিসাব (1840), অবচয় খরচ হিসাব (5660) এবং অবচয়/নিষ্পত্তি হিসাব (1845)।'))
MOVE(st, 'VAN', 'DEF', 1, 600000)
J(st, 'Purchase Order Delivery', 'মাল গ্রহণ', [('1840', 600000, None, 'Delivery van', 'ডেলিভারি ভ্যান'), ('1550', -600000)])
J(st, 'Supplier Invoice', 'সরবরাহকারীর ইনভয়েস', [('1550', 600000), ('2100', -600000, S('Uttara Motors'))])

st = step('2026-02-02', 'q1', ('Supplier payment', 'সরবরাহকারীকে পেমেন্ট'),
  ('Pay for the van', 'ভ্যানের দাম পরিশোধ'),
  ('The van is paid in full by bank transfer.', 'ব্যাংক ট্রান্সফারে ভ্যানের পুরো দাম পরিশোধ করা হলো।'),
  'Purchases → Payments to Suppliers',
  ('FA allocates the payment to the invoice, so Uttara Motors no longer shows a balance.',
   'FA পেমেন্টটি ইনভয়েসের সাথে মিলিয়ে (অ্যালোকেট করে) দেয়, ফলে উত্তরা মোটরসের আর কোনো বকেয়া থাকে না।'))
J(st, 'Supplier Payment', 'সরবরাহকারীকে পেমেন্ট', [('2100', 600000, S('Uttara Motors')), ('1060', -600000)])

st = step('2026-02-03', 'q1', ('Purchase order', 'ক্রয় আদেশ'),
  ('Order office chairs for resale', 'পুনঃবিক্রয়ের জন্য অফিস চেয়ারের অর্ডার'),
  ('Nodi does not make chairs; it buys them to sell with its desks. Farhana orders 50 chairs at ৳3,000 + 15% VAT from Dhaka Chair House.',
   'নদী চেয়ার বানায় না; ডেস্কের সাথে বিক্রির জন্য কিনে আনে। ফারহানা ঢাকা চেয়ার হাউস থেকে ৳3,000 + 15% ভ্যাট দরে 50টি চেয়ার অর্ডার করলেন।'),
  'Purchases → Purchase Order Entry', None,
  nogl=('No goods or money have moved, so there is no GL entry.', 'মাল বা টাকা কিছুই হাতবদল হয়নি, তাই জিএল এন্ট্রি নেই।'))

st = step('2026-02-05', 'q1', ('Goods received (GRN)', 'মাল গ্রহণ (GRN)'),
  ('The chairs arrive', 'চেয়ার এসে পৌঁছাল'),
  ('All 50 chairs arrive at the main warehouse.', 'সব 50টি চেয়ার প্রধান গুদামে পৌঁছাল।'),
  'Purchases → Outstanding Purchase Orders Maintenance → Receive',
  ('Inventory is valued without VAT: input VAT is claimed back, so it is not part of the cost.',
   'মজুদের মূল্য ভ্যাট ছাড়া ধরা হয়: ইনপুট ভ্যাট ফেরত/সমন্বয় পাওয়া যায়, তাই এটি খরচের অংশ নয়।'))
MOVE(st, 'CHAIR', 'DEF', 50, 3000)
J(st, 'Purchase Order Delivery', 'মাল গ্রহণ', [('1510', 150000, None, '50 × Office chair', '50 × অফিস চেয়ার'), ('1550', -150000)])

st = step('2026-02-06', 'q1', ('Supplier invoice with VAT', 'ভ্যাটসহ সরবরাহকারীর ইনভয়েস'),
  ('Dhaka Chair House\'s bill', 'ঢাকা চেয়ার হাউসের বিল'),
  ('The chair invoice arrives: ৳150,000 + 15% VAT ৳22,500 = ৳172,500.',
   'চেয়ারের ইনভয়েস এল: ৳150,000 + 15% ভ্যাট ৳22,500 = ৳172,500।'),
  'Purchases → Supplier Invoices',
  ('FA posts input VAT to the tax type\'s purchasing account. In the default chart both VAT directions share 2150, so input VAT reduces what you owe the tax office.',
   'FA ইনপুট ভ্যাট ট্যাক্স টাইপের ক্রয় হিসাবে পোস্ট করে। ডিফল্ট হিসাব তালিকায় দুই দিকের ভ্যাটই 2150-এ যায়, তাই ইনপুট ভ্যাট সরকারের কাছে দেনা কমায়।'))
J(st, 'Supplier Invoice', 'সরবরাহকারীর ইনভয়েস', [('1550', 150000), ('2150', 22500, None, 'Input VAT 15%', 'ইনপুট ভ্যাট 15%'), ('2100', -172500, S('Dhaka Chair House'))])
VATL(st, 'in', 150000, 22500, 'Supplier Invoice', 'Dhaka Chair House')

st = step('2026-02-10', 'q1', ('Supplier credit note + inventory adjustment', 'সরবরাহকারীর ক্রেডিট নোট + মজুদ সমন্বয়'),
  ('Return two broken chairs', 'দুটি ভাঙা চেয়ার ফেরত'),
  ('Two chairs have cracked bases. They go back to Dhaka Chair House, which issues a credit note for ৳6,000 + VAT ৳900.',
   'দুটি চেয়ারের ভিত্তি ফাটা। সেগুলো ঢাকা চেয়ার হাউসে ফেরত গেল; তারা ৳6,000 + ভ্যাট ৳900-এর ক্রেডিট নোট দিল।'),
  'Purchases → Supplier Credit Notes (two GL lines), then Items and Inventory → Inventory Adjustments (Quantity: −2)',
  ('The credit note takes the ৳6,900 off what Nodi owes, with two GL lines: ৳6,000 to the adjustment account 5040 and the ৳900 VAT to 2150. The inventory adjustment then takes the two chairs out of stock at their average cost, debiting 5040 again. The two 5040 lines cancel out, so the net effect is exactly: supplier down ৳6,900, chairs down ৳6,000, input VAT down ৳900.',
   'ক্রেডিট নোট দুটি জিএল লাইনে নদীর দেনা থেকে ৳6,900 কমায়: ৳6,000 সমন্বয় হিসাব 5040-এ আর ৳900 ভ্যাট 2150-এ। তারপর মজুদ সমন্বয় দুটি চেয়ারকে গড় খরচে মজুদ থেকে বাদ দেয় এবং আবার 5040 ডেবিট করে। 5040-এর দুই লাইন কাটাকাটি হয়ে যায়, ফলে নিট ফল ঠিক এই: সরবরাহকারীর দেনা ৳6,900 কম, চেয়ার ৳6,000 কম, ইনপুট ভ্যাট ৳900 কম।'))
st['warn'] = ('Why not credit the received chairs directly? In FrontAccounting 2.4.20, a supplier credit note entered against received items (the quantity column on the credit note screen) posts the inventory line on the wrong side and lowers the item\'s average cost; the difference ends up in 4450. We found this by entering this step in FA. Until it is fixed, use GL lines plus an inventory adjustment as shown here, and check the GL entry of any supplier credit note before you rely on it.',
              'গ্রহণ করা চেয়ার সরাসরি ক্রেডিট করা হলো না কেন? FrontAccounting 2.4.20-এ গ্রহণ করা আইটেমের বিপরীতে (ক্রেডিট নোট স্ক্রিনের পরিমাণ কলামে) সরবরাহকারীর ক্রেডিট নোট দিলে মজুদের লাইন উল্টো দিকে পোস্ট হয় এবং আইটেমের গড় খরচ কমে যায়; পার্থক্যটি 4450-এ চলে যায়। এই ধাপটি FA-তে এন্ট্রি দিতে গিয়ে আমরা এটি পেয়েছি। ঠিক না হওয়া পর্যন্ত এখানে দেখানো মতো জিএল লাইন ও মজুদ সমন্বয় ব্যবহার করুন, আর যেকোনো সরবরাহকারী ক্রেডিট নোটের জিএল এন্ট্রি যাচাই করে নিন।')
J(st, 'Supplier Credit Note', 'সরবরাহকারীর ক্রেডিট নোট', [('2100', 6900, S('Dhaka Chair House')), ('5040', -6000, None, '2 × Office chair returned', '2 × অফিস চেয়ার ফেরত'), ('2150', -900, None, 'Input VAT reversed', 'ইনপুট ভ্যাট বাদ')])
MOVE(st, 'CHAIR', 'DEF', -2, 3000)
J(st, 'Inventory Adjustment', 'মজুদ সমন্বয়', [('5040', 6000, None, '2 × Office chair returned to supplier', '2 × অফিস চেয়ার সরবরাহকারীকে ফেরত'), ('1510', -6000)])
VATL(st, 'in', -6000, -900, 'Supplier Credit Note', 'Dhaka Chair House')

st = step('2026-02-15', 'q1', ('Supplier payment with discount', 'বাট্টাসহ সরবরাহকারীকে পেমেন্ট'),
  ('Pay Sylhet Timber early', 'সিলেট টিম্বারকে আগেভাগে পরিশোধ'),
  ('Sylhet Timber offers ৳5,000 off for paying before the due date. Nodi pays ৳595,000 and the bill of ৳600,000 is settled.',
   'নির্ধারিত তারিখের আগে পরিশোধ করলে সিলেট টিম্বার ৳5,000 ছাড় দিল। নদী ৳595,000 দিল, আর ৳600,000-এর বিল পুরো মিটে গেল।'),
  'Purchases → Payments to Suppliers (Amount of Discount: 5,000)',
  ('The discount received is a gain: FA credits the supplier\'s payment discount account (5060 by default).',
   'প্রাপ্ত বাট্টা একটি লাভ: FA সরবরাহকারীর পেমেন্ট ডিসকাউন্ট হিসাবে (ডিফল্ট 5060) ক্রেডিট করে।'))
J(st, 'Supplier Payment', 'সরবরাহকারীকে পেমেন্ট', [('2100', 600000, S('Sylhet Timber')), ('5060', -5000), ('1060', -595000)])

st = step('2026-02-20', 'q1', ('Foreign currency payment', 'বৈদেশিক মুদ্রায় পেমেন্ট'),
  ('Pay Shenzhen: the dollar has risen', 'শেনজেনকে পরিশোধ: ডলারের দাম বেড়েছে'),
  ('Nodi pays the US$500 from its taka account. Today\'s rate is ৳122, so the bank pays out ৳61,000, ৳1,000 more than the ৳60,000 booked on 15 January.',
   'নদী টাকার হিসাব থেকে US$500 পরিশোধ করল। আজকের হার ৳122, তাই ব্যাংক থেকে গেল ৳61,000, যা 15 জানুয়ারিতে বুক করা ৳60,000-এর চেয়ে ৳1,000 বেশি।'),
  'Purchases → Payments to Suppliers (Bank Amount: 61,000)',
  ('When the payment is allocated to the invoice, FA posts the difference between the two rates to the exchange variance account (4450). Here it is a ৳1,000 loss, so 4450 is debited.',
   'পেমেন্টটি ইনভয়েসে অ্যালোকেট হলে FA দুই হারের পার্থক্য বিনিময় পার্থক্য হিসাবে (4450) পোস্ট করে। এখানে ৳1,000 ক্ষতি, তাই 4450 ডেবিট।'))
J(st, 'Supplier Payment', 'সরবরাহকারীকে পেমেন্ট', [('2100', 61000, S('Shenzhen Hardware Co.'), 'US$500 × 122', 'US$500 × 122'), ('1060', -61000),
   ('2100', -1000, S('Shenzhen Hardware Co.'), 'Exchange variance', 'বিনিময় পার্থক্য'), ('4450', 1000, None, 'Exchange variance', 'বিনিময় পার্থক্য')])

# ---- manufacturing
WOQ = 90
st = step('2026-03-02', 'q1', ('Work order (assemble)', 'ওয়ার্ক অর্ডার (অ্যাসেম্বল)'),
  ('The workshop makes 90 desks', 'কারখানায় 90টি ডেস্ক তৈরি'),
  ('The bill of materials for one desk is 4 teak planks and 1 hardware kit. Making 90 desks uses 360 planks and 90 kits. Labour of ৳500 a desk (৳45,000) and factory overheads of ৳300 a desk (৳27,000, paid from the bank) are added on the work order.',
   'একটি ডেস্কের বিল অব ম্যাটেরিয়ালস: 4টি সেগুন তক্তা ও 1টি হার্ডওয়্যার কিট। 90টি ডেস্কে লাগল 360টি তক্তা ও 90টি কিট। ওয়ার্ক অর্ডারে প্রতি ডেস্কে ৳500 মজুরি (৳45,000) ও ৳300 কারখানা ওভারহেড (৳27,000, ব্যাংক থেকে পরিশোধিত) যোগ করা হলো।'),
  'Manufacturing → Work Order Entry (Type: Assemble)',
  ('An Assemble work order is produced as soon as it is saved. FA moves every cost through Work In Progress (1530): labour and overheads in, materials in, then the finished desks out. Labour is credited to Wages (5410) because the workers\' pay is already booked there; this moves that part of payroll into the cost of the desks. Cost per desk: ৳666,000 ÷ 90 = ৳7,400.',
   'Assemble ধরনের ওয়ার্ক অর্ডার সেভ করার সাথে সাথেই উৎপাদন হয়। FA সব খরচ চলমান উৎপাদন (1530) দিয়ে নেয়: মজুরি ও ওভারহেড ঢোকে, কাঁচামাল ঢোকে, তারপর তৈরি ডেস্ক বেরিয়ে যায়। মজুরি বেতন হিসাবে (5410) ক্রেডিট হয়, কারণ শ্রমিকদের বেতন সেখানেই বুক হয়; এতে বেতনের ওই অংশ ডেস্কের খরচে চলে যায়। প্রতি ডেস্কের খরচ: ৳666,000 ÷ 90 = ৳7,400।'))
J(st, 'Journal Entry (overhead)', 'জার্নাল এন্ট্রি (ওভারহেড)', [('1530', 27000, None, 'Overhead 90 × 300', 'ওভারহেড 90 × 300'), ('1060', -27000)])
J(st, 'Journal Entry (labour)', 'জার্নাল এন্ট্রি (মজুরি)', [('1530', 45000, None, 'Labour 90 × 500', 'মজুরি 90 × 500'), ('5410', -45000)])
MOVE(st, 'PLANK', 'DEF', -4 * WOQ)
MOVE(st, 'HWKIT', 'DEF', -WOQ)
mat = 4 * WOQ * 1500 + WOQ * 600
J(st, 'Work Order Production', 'ওয়ার্ক অর্ডার উৎপাদন', [('1520', -4 * WOQ * 1500, None, '360 × Teak plank', '360 × সেগুন তক্তা'), ('1520', -WOQ * 600, None, '90 × Hardware kit', '90 × হার্ডওয়্যার কিট'), ('1530', mat)])
tot = mat + 27000 + 45000
MOVE(st, 'DESK', 'DEF', WOQ, tot / WOQ)
J(st, 'Work Order', 'ওয়ার্ক অর্ডার', [('1540', tot, None, '90 × Office desk @ 7,400', '90 × অফিস ডেস্ক @ 7,400'), ('1530', -tot)])

st = step('2026-03-05', 'q1', ('Supplier payment (part)', 'সরবরাহকারীকে আংশিক পেমেন্ট'),
  ('Part-pay Dhaka Chair House', 'ঢাকা চেয়ার হাউসকে আংশিক পরিশোধ'),
  ('Nodi pays ৳100,000 towards the chair invoice. The rest waits until next year.',
   'নদী চেয়ারের ইনভয়েসের জন্য ৳100,000 দিল। বাকিটা পরের বছরের জন্য রইল।'),
  'Purchases → Payments to Suppliers',
  ('A part payment is allocated to the invoice; the invoice stays open for the remaining amount.',
   'আংশিক পেমেন্ট ইনভয়েসে অ্যালোকেট হয়; বাকি টাকার জন্য ইনভয়েসটি খোলা থাকে।'))
J(st, 'Supplier Payment', 'সরবরাহকারীকে পেমেন্ট', [('2100', 100000, S('Dhaka Chair House')), ('1060', -100000)])

# ---- first big sale
GO = 'Green Office Ltd.'
st = step('2026-03-06', 'q1', ('Sales quotation', 'বিক্রয় কোটেশন'),
  ('A quotation for Green Office', 'গ্রিন অফিসের জন্য কোটেশন'),
  ('Green Office Ltd. is fitting out a new floor. Nodi quotes 20 desks at ৳%s, 20 chairs at ৳4,500 with a 10%% discount, installation for ৳5,000 and ৳3,000 for delivery, all plus 15%% VAT.' % f'{DESK_PRICE:,}',
   'গ্রিন অফিস লিমিটেড নতুন একটি ফ্লোর সাজাচ্ছে। নদী কোটেশন দিল: ৳%s দরে 20টি ডেস্ক, 10%% ছাড়ে ৳4,500 দরে 20টি চেয়ার, ৳5,000 ইনস্টলেশন ও ৳3,000 ডেলিভারি চার্জ, সবকিছুর উপর 15%% ভ্যাট।' % f'{DESK_PRICE:,}'),
  'Sales → Sales Quotation Entry', None,
  nogl=('A quotation is an offer, so there is no GL entry.', 'কোটেশন শুধু একটি প্রস্তাব, তাই জিএল এন্ট্রি নেই।'))

st = step('2026-03-10', 'q1', ('Sales order', 'বিক্রয় আদেশ'),
  ('Green Office accepts', 'গ্রিন অফিস রাজি হলো'),
  ('Green Office accepts the quotation. Nodi turns it into a sales order with one click.',
   'গ্রিন অফিস কোটেশন গ্রহণ করল। নদী এক ক্লিকে সেটিকে বিক্রয় আদেশে রূপান্তর করল।'),
  'Sales → Sales Quotation Inquiry → Sales order (or Sales → Sales Order Entry)', None,
  nogl=('An order reserves the goods for the customer but moves nothing, so there is no GL entry.',
        'অর্ডার গ্রাহকের জন্য মাল সংরক্ষণ করে, কিন্তু কিছু হাতবদল হয় না, তাই জিএল এন্ট্রি নেই।'))

st = step('2026-03-15', 'q1', ('Delivery note', 'ডেলিভারি নোট'),
  ('Deliver the desks and chairs', 'ডেস্ক ও চেয়ার ডেলিভারি'),
  ('The van takes 20 desks and 20 chairs to Green Office.', 'ভ্যান 20টি ডেস্ক ও 20টি চেয়ার গ্রিন অফিসে পৌঁছে দিল।'),
  'Sales → Delivery Against Sales Orders',
  ('FA posts the cost of the goods at delivery, at each item\'s average cost: desks ৳7,400, chairs ৳3,000. Each item\'s own inventory account is credited.',
   'FA ডেলিভারির সময়েই মালের খরচ পোস্ট করে, প্রতিটি আইটেমের গড় খরচে: ডেস্ক ৳7,400, চেয়ার ৳3,000। প্রতিটি আইটেমের নিজস্ব মজুদ হিসাব ক্রেডিট হয়।'))
MOVE(st, 'DESK', 'DEF', -20)
MOVE(st, 'CHAIR', 'DEF', -20)
J(st, 'Delivery Note', 'ডেলিভারি নোট', [('5010', 20 * 7400, C(GO), '20 × Office desk', '20 × অফিস ডেস্ক'), ('1540', -20 * 7400),
   ('5010', 20 * 3000, C(GO), '20 × Office chair', '20 × অফিস চেয়ার'), ('1510', -20 * 3000)])

desks = 20 * DESK_PRICE
chairs_g = 20 * CHAIR_PRICE
disc = chairs_g * 0.10
net = desks + chairs_g - disc + 5000
vat_items = r2(net * VAT)
vat_frt = r2(3000 * VAT)
inv1 = net + 3000 + vat_items + vat_frt
st = step('2026-03-15', 'q1', ('Sales invoice', 'বিক্রয় ইনভয়েস'),
  ('Invoice Green Office', 'গ্রিন অফিসকে ইনভয়েস'),
  (f'The delivery is invoiced: goods and installation ৳{net:,.0f} after the chair discount, delivery ৳3,000, VAT ৳{vat_items+vat_frt:,.0f}. Total ৳{inv1:,.0f}, due in 30 days.',
   f'ডেলিভারির ইনভয়েস হলো: চেয়ারের ছাড়ের পর পণ্য ও ইনস্টলেশন ৳{net:,.0f}, ডেলিভারি ৳3,000, ভ্যাট ৳{vat_items+vat_frt:,.0f}। মোট ৳{inv1:,.0f}, 30 দিনের মধ্যে পরিশোধযোগ্য।'),
  'Sales → Invoice Against Sales Delivery',
  ('Each sales line is credited at its full price, and the line discount is debited to Discounts Given (4510), so you can see both. The delivery charge goes to Shipping & Handling (4430). VAT is charged on the delivery too, because the tax group\'s Shipping Tax box is ticked.',
   'প্রতিটি বিক্রয় লাইন পূর্ণ দামে ক্রেডিট হয়, আর লাইনের ছাড় প্রদত্ত ছাড় হিসাবে (4510) ডেবিট হয়, ফলে দুটোই দেখা যায়। ডেলিভারি চার্জ যায় Shipping & Handling-এ (4430)। ট্যাক্স গ্রুপে Shipping Tax টিক দেওয়া আছে বলে ডেলিভারির উপরও ভ্যাট বসে।'))
J(st, 'Sales Invoice', 'বিক্রয় ইনভয়েস', [('1200', inv1, C(GO)),
   ('4010', -desks, None, '20 × Office desk', '20 × অফিস ডেস্ক'),
   ('4010', -chairs_g, None, '20 × Office chair', '20 × অফিস চেয়ার'),
   ('4510', disc, None, '10% discount on chairs', 'চেয়ারে 10% ছাড়'),
   ('4010', -5000, None, 'Installation', 'ইনস্টলেশন'),
   ('4430', -3000, None, 'Delivery charge', 'ডেলিভারি চার্জ'),
   ('2150', -(vat_items + vat_frt), None, 'Output VAT 15%', 'আউটপুট ভ্যাট 15%')])
VATL(st, 'out', net + 3000, vat_items + vat_frt, 'Sales Invoice', GO)

cr_net = 2 * CHAIR_PRICE * 0.9
cr_vat = r2(cr_net * VAT)
st = step('2026-03-20', 'q1', ('Customer credit note', 'গ্রাহকের ক্রেডিট নোট'),
  ('Green Office returns two chairs', 'গ্রিন অফিস দুটি চেয়ার ফেরত দিল'),
  (f'Green Office has two chairs too many. They come back in perfect condition and go back on the shelf. The credit note is ৳{cr_net:,.0f} + VAT ৳{cr_vat:,.0f} = ৳{cr_net+cr_vat:,.0f}.',
   f'গ্রিন অফিসের দুটি চেয়ার বেশি হয়ে গেছে। সেগুলো ভালো অবস্থায় ফেরত এসে আবার মজুদে উঠল। ক্রেডিট নোট ৳{cr_net:,.0f} + ভ্যাট ৳{cr_vat:,.0f} = ৳{cr_net+cr_vat:,.0f}।'),
  'Sales → Customer Credit Notes (Return to inventory location: Main warehouse)',
  ('A credit note is a sales invoice in reverse. Because the chairs go back into stock, FA also reverses their cost: inventory up, cost of goods sold down.',
   'ক্রেডিট নোট হলো উল্টো বিক্রয় ইনভয়েস। চেয়ার মজুদে ফিরে যাওয়ায় FA তাদের খরচও উল্টে দেয়: মজুদ বাড়ে, বিক্রীত পণ্যের ব্যয় কমে।'))
MOVE(st, 'CHAIR', 'DEF', 2)
J(st, 'Customer Credit Note', 'গ্রাহকের ক্রেডিট নোট', [('5010', -6000, C(GO), '2 × Office chair back to stock', '2 × অফিস চেয়ার মজুদে ফেরত'), ('1510', 6000),
   ('4010', 2 * CHAIR_PRICE, None, '2 × Office chair', '2 × অফিস চেয়ার'), ('4510', -2 * CHAIR_PRICE * 0.1, None, '10% discount reversed', '10% ছাড় বাদ'),
   ('2150', cr_vat, None, 'Output VAT reversed', 'আউটপুট ভ্যাট বাদ'), ('1200', -(cr_net + cr_vat), C(GO))])
VATL(st, 'out', -cr_net, -cr_vat, 'Customer Credit Note', GO)

# ======================================================== Q2
due = inv1 - (cr_net + cr_vat)
pay = int(due // 1000 - 3) * 1000
pdisc = r2(due - pay)
st = step('2026-04-10', 'q2', ('Customer payment with discount', 'বাট্টাসহ গ্রাহকের পেমেন্ট'),
  ('Green Office pays early', 'গ্রিন অফিস আগেভাগে পরিশোধ করল'),
  (f'Green Office owes ৳{due:,.0f} (the invoice less the credit note). Nodi agrees to round it down: Green Office pays ৳{pay:,.0f} and the ৳{pdisc:,.0f} difference is given as a prompt payment discount.',
   f'গ্রিন অফিসের দেনা ৳{due:,.0f} (ইনভয়েস বাদ ক্রেডিট নোট)। নদী অঙ্কটি কমিয়ে নিতে রাজি হলো: গ্রিন অফিস দিল ৳{pay:,.0f}, আর ৳{pdisc:,.0f} পার্থক্য দ্রুত পরিশোধের বাট্টা হিসেবে ছাড় দেওয়া হলো।'),
  'Sales → Customer Payments (Amount of Discount)',
  ('Allocate the payment to both the invoice and the credit note so that all three show as settled. The discount is a cost of collecting early, debited to Prompt Payment Discounts (4500).',
   'পেমেন্টটি ইনভয়েস ও ক্রেডিট নোট দুটোতেই অ্যালোকেট করুন, যাতে তিনটিই নিষ্পন্ন দেখায়। বাট্টা আগেভাগে আদায়ের খরচ, যা দ্রুত পরিশোধের বাট্টা হিসাবে (4500) ডেবিট হয়।'))
J(st, 'Customer Payment', 'গ্রাহকের পেমেন্ট', [('1060', pay), ('4500', pdisc, C(GO)), ('1200', -due, C(GO))])

st = step('2026-04-15', 'q2', ('Supplier invoice for a service (GL lines)', 'সেবার জন্য সরবরাহকারীর ইনভয়েস (জিএল লাইন)'),
  ('A newspaper advertising campaign', 'সংবাদপত্রে বিজ্ঞাপন প্রচার'),
  ('Prothom Ads runs a month of newspaper ads for ৳20,000 + 15% VAT. The bill is not paid this year.',
   'প্রথম অ্যাডস এক মাস সংবাদপত্রে বিজ্ঞাপন দিল ৳20,000 + 15% ভ্যাটে। বিলটি এ বছর পরিশোধ হয়নি।'),
  'Purchases → Supplier Invoices (add GL lines, no items)',
  ('An invoice with no stock items is entered with GL lines. Enter the expense on one line and the VAT on a second line to 2150: FA records it in the tax report because 2150 is a tax account.',
   'মজুদ আইটেম ছাড়া ইনভয়েস জিএল লাইন দিয়ে দেওয়া হয়। এক লাইনে খরচ আর দ্বিতীয় লাইনে 2150-এ ভ্যাট দিন: 2150 একটি ট্যাক্স হিসাব বলে FA এটি ট্যাক্স রিপোর্টে রাখে।'))
J(st, 'Supplier Invoice', 'সরবরাহকারীর ইনভয়েস', [('5615', 20000), ('2150', 3000, None, 'Input VAT 15%', 'ইনপুট ভ্যাট 15%'), ('2100', -23000, S('Prothom Ads'))])
VATL(st, 'in', 20000, 3000, 'Supplier Invoice', 'Prothom Ads')

cs_net = 5 * CHAIR_PRICE
cs_vat = r2(cs_net * VAT)
WALK = 'Walk-in Customer'
st = step('2026-05-05', 'q2', ('Cash sale (direct invoice)', 'নগদ বিক্রয় (সরাসরি ইনভয়েস)'),
  ('A shop owner buys five chairs for cash', 'একজন দোকানমালিক নগদে পাঁচটি চেয়ার কিনলেন'),
  (f'A walk-in buyer takes 5 chairs and pays ৳{cs_net+cs_vat:,.0f} in cash on the spot.',
   f'একজন খুচরা ক্রেতা 5টি চেয়ার নিয়ে সাথে সাথে নগদ ৳{cs_net+cs_vat:,.0f} দিলেন।'),
  'Sales → Direct Invoice (Payment: Cash Only)',
  ('A direct invoice delivers and invoices at once. With cash payment terms FA also records the receipt into the point of sale\'s cash account, which here is Petty Cash. Three documents, one screen.',
   'সরাসরি ইনভয়েস একসাথে ডেলিভারি ও ইনভয়েস করে। নগদ পেমেন্ট শর্তে FA পয়েন্ট অব সেলের নগদ হিসাবে (এখানে ক্ষুদ্র নগদ তহবিল) টাকা গ্রহণও লিখে নেয়। এক স্ক্রিনে তিনটি ডকুমেন্ট।'))
MOVE(st, 'CHAIR', 'DEF', -5)
J(st, 'Delivery Note', 'ডেলিভারি নোট', [('5010', 15000, C(WALK), '5 × Office chair', '5 × অফিস চেয়ার'), ('1510', -15000)])
J(st, 'Sales Invoice', 'বিক্রয় ইনভয়েস', [('1200', cs_net + cs_vat, C(WALK)), ('4010', -cs_net, None, '5 × Office chair', '5 × অফিস চেয়ার'), ('2150', -cs_vat, None, 'Output VAT 15%', 'আউটপুট ভ্যাট 15%')])
J(st, 'Customer Payment', 'গ্রাহকের পেমেন্ট', [('1065', cs_net + cs_vat), ('1200', -(cs_net + cs_vat), C(WALK))])
VATL(st, 'out', cs_net, cs_vat, 'Sales Invoice', WALK)

st = step('2026-06-30', 'q2', ('Inventory adjustment', 'মজুদ সমন্বয়'),
  ('Half-year stock count: water-damaged planks', 'ষাণ্মাসিক মজুদ গণনা: পানিতে নষ্ট তক্তা'),
  ('At the half-year stock count, 5 planks are found warped by a roof leak and are thrown away.',
   'ষাণ্মাসিক মজুদ গণনায় দেখা গেল ছাদ চুইয়ে পানি পড়ে 5টি তক্তা বেঁকে গেছে; সেগুলো ফেলে দেওয়া হলো।'),
  'Items and Inventory → Inventory Adjustments (Quantity: −5)',
  ('A negative adjustment takes stock out at average cost. The other side goes to the item\'s adjustment account, which in the default chart is 5040 Purchase price Variance.',
   'ঋণাত্মক সমন্বয় গড় খরচে মজুদ কমায়। অন্য দিক যায় আইটেমের সমন্বয় হিসাবে, যা ডিফল্ট হিসাব তালিকায় 5040 Purchase price Variance।'))
MOVE(st, 'PLANK', 'DEF', -5)
J(st, 'Inventory Adjustment', 'মজুদ সমন্বয়', [('5040', 7500, None, '5 × Teak plank written off', '5 × সেগুন তক্তা বাতিল'), ('1520', -7500)])

st = step('2026-06-30', 'q2', ('Bank payment, split', 'ব্যাংক পেমেন্ট, একাধিক লাইন'),
  ('First loan instalment with interest', 'সুদসহ ঋণের প্রথম কিস্তি'),
  ('The bank takes the first half-yearly instalment: ৳100,000 of the loan plus ৳30,000 interest.',
   'ব্যাংক প্রথম ষাণ্মাসিক কিস্তি কেটে নিল: ঋণের ৳100,000 ও সুদ ৳30,000।'),
  'Banking and General Ledger → Payments (two lines)',
  ('One payment, two GL lines. Repaying the loan reduces a liability; the interest is an expense.',
   'একটি পেমেন্ট, দুটি জিএল লাইন। ঋণ পরিশোধে দায় কমে; সুদ একটি খরচ।'))
J(st, 'Bank Payment', 'ব্যাংক পেমেন্ট', [('2620', 100000, None, 'Loan principal', 'ঋণের আসল'), ('5690', 30000, None, 'Loan interest', 'ঋণের সুদ'), ('1060', -130000)])

# ======================================================== Q3
st = step('2026-07-01', 'q3', ('Bank payment to a prepaid account', 'অগ্রিম খরচ হিসাবে ব্যাংক পেমেন্ট'),
  ('Insurance for one year', 'এক বছরের বীমা'),
  ('Nodi insures the workshop and stock for one year from 1 July 2026 to 30 June 2027, paying ৳60,000.',
   'নদী 1 জুলাই 2026 থেকে 30 জুন 2027 পর্যন্ত এক বছরের জন্য কারখানা ও মজুদের বীমা করল, প্রিমিয়াম ৳60,000।'),
  'Banking and General Ledger → Payments (account 1400)',
  ('Half of this cover belongs to next year, so the payment goes to Prepaid Expenses, an asset. Account 1400 is not in the default chart: add it in Banking and General Ledger → GL Accounts under Current Assets. Step 44 moves this year\'s half to expense.',
   'এই বীমার অর্ধেক পরের বছরের, তাই পেমেন্ট যায় অগ্রিম পরিশোধিত খরচে, যা একটি সম্পদ। 1400 হিসাবটি ডিফল্ট তালিকায় নেই: Banking and General Ledger → GL Accounts-এ Current Assets-এর অধীনে যোগ করুন। ধাপ 44 এই বছরের অর্ধেক খরচে নেয়।'))
J(st, 'Bank Payment', 'ব্যাংক পেমেন্ট', [('1400', 60000, None, 'Insurance Jul 2026–Jun 2027', 'বীমা জুলাই 2026–জুন 2027'), ('1060', -60000)])

def vat_balance(upto):
    return -sum(g['amt'] for g in B.gl if g['acct'] == '2150' and g['date'] <= upto)
vat_h1 = r2(vat_balance('2026-06-30'))
st = step('2026-07-15', 'q3', ('VAT payment', 'ভ্যাট পরিশোধ'),
  ('Pay the VAT for January–June', 'জানুয়ারি–জুনের ভ্যাট পরিশোধ'),
  (f'Farhana runs the tax report for January–June: output VAT minus input VAT leaves ৳{vat_h1:,.0f} to pay. She pays it to the VAT office.',
   f'ফারহানা জানুয়ারি–জুনের ট্যাক্স রিপোর্ট দেখলেন: আউটপুট ভ্যাট থেকে ইনপুট ভ্যাট বাদ দিলে দেনা ৳{vat_h1:,.0f}। তিনি তা ভ্যাট অফিসে জমা দিলেন।'),
  'Banking and General Ledger → Tax Inquiry, then → Payments (account 2150)',
  ('Paying VAT clears the liability. It is not an expense: the company only collected it for the government.',
   'ভ্যাট পরিশোধে দায় মিটে যায়। এটি খরচ নয়: কোম্পানি শুধু সরকারের হয়ে তা আদায় করেছিল।'))
J(st, 'Bank Payment', 'ব্যাংক পেমেন্ট', [('2150', vat_h1, None, 'VAT Jan–Jun 2026', 'ভ্যাট জানুয়ারি–জুন 2026'), ('1060', -vat_h1)])
VATL(st, 'paid', 0, vat_h1, 'Bank Payment', 'VAT office')

st = step('2026-08-10', 'q3', ('Location transfer', 'লোকেশন ট্রান্সফার'),
  ('Desks for the new showroom', 'নতুন শোরুমের জন্য ডেস্ক'),
  ('Nodi opens a small showroom in Dhanmondi and moves 10 desks there from the main warehouse.',
   'নদী ধানমন্ডিতে ছোট একটি শোরুম খুলল এবং প্রধান গুদাম থেকে 10টি ডেস্ক সেখানে পাঠাল।'),
  'Items and Inventory → Inventory Location Transfers', None,
  nogl=('Stock moves between two locations of the same company, and both use the same inventory account. The total value does not change, so FA writes no GL entry. Inventory reports by location show the move.',
        'একই কোম্পানির দুই লোকেশনের মধ্যে মজুদ সরে, আর দুটিই একই মজুদ হিসাব ব্যবহার করে। মোট মূল্য বদলায় না, তাই FA জিএল এন্ট্রি দেয় না। লোকেশনভিত্তিক মজুদ রিপোর্টে স্থানান্তর দেখা যায়।'))
MOVE(st, 'DESK', 'DEF', -10)
MOVE(st, 'DESK', 'SHOW', 10)

LV = 'Lake View Hotel'
lv_net = 3 * DESK_PRICE
lv_vat = r2(lv_net * VAT)
st = step('2026-08-20', 'q3', ('Direct invoice on credit', 'বাকিতে সরাসরি ইনভয়েস'),
  ('Lake View Hotel buys three desks', 'লেক ভিউ হোটেল তিনটি ডেস্ক কিনল'),
  (f'The manager of Lake View Hotel picks 3 desks at the showroom, to pay in 30 days. Invoice ৳{lv_net:,.0f} + VAT ৳{lv_vat:,.0f} = ৳{lv_net+lv_vat:,.0f}.',
   f'লেক ভিউ হোটেলের ম্যানেজার শোরুম থেকে 30 দিনের বাকিতে 3টি ডেস্ক নিলেন। ইনভয়েস ৳{lv_net:,.0f} + ভ্যাট ৳{lv_vat:,.0f} = ৳{lv_net+lv_vat:,.0f}।'),
  'Sales → Direct Invoice (Deliver from: Showroom)',
  ('The goods leave the showroom location, so its stock goes down. The GL entries are the same as any delivery and invoice.',
   'মাল শোরুম লোকেশন থেকে বের হয়, তাই সেখানকার মজুদ কমে। জিএল এন্ট্রি অন্য যেকোনো ডেলিভারি ও ইনভয়েসের মতোই।'))
MOVE(st, 'DESK', 'SHOW', -3)
J(st, 'Delivery Note', 'ডেলিভারি নোট', [('5010', 3 * 7400, C(LV), '3 × Office desk', '3 × অফিস ডেস্ক'), ('1540', -3 * 7400)])
J(st, 'Sales Invoice', 'বিক্রয় ইনভয়েস', [('1200', lv_net + lv_vat, C(LV)), ('4010', -lv_net, None, '3 × Office desk', '3 × অফিস ডেস্ক'), ('2150', -lv_vat, None, 'Output VAT 15%', 'আউটপুট ভ্যাট 15%')])
VATL(st, 'out', lv_net, lv_vat, 'Sales Invoice', LV)

st = step('2026-09-05', 'q3', ('Sales order', 'বিক্রয় আদেশ'),
  ('Green Office orders again', 'গ্রিন অফিস আবার অর্ডার দিল'),
  ('Happy with the first lot, Green Office orders 15 more desks for another floor.',
   'প্রথম চালানে সন্তুষ্ট হয়ে গ্রিন অফিস আরেকটি ফ্লোরের জন্য আরও 15টি ডেস্ক অর্ডার দিল।'),
  'Sales → Sales Order Entry', None,
  nogl=('No GL entry until the goods are delivered.', 'মাল ডেলিভারি না হওয়া পর্যন্ত জিএল এন্ট্রি নেই।'))

st = step('2026-09-10', 'q3', ('Delivery note', 'ডেলিভারি নোট'),
  ('Deliver 15 desks', '15টি ডেস্ক ডেলিভারি'),
  ('The 15 desks leave the main warehouse.', '15টি ডেস্ক প্রধান গুদাম থেকে বের হলো।'),
  'Sales → Delivery Against Sales Orders',
  ('Cost of goods sold at the average cost of ৳7,400 a desk.', 'প্রতি ডেস্ক ৳7,400 গড় খরচে বিক্রীত পণ্যের ব্যয়।'))
MOVE(st, 'DESK', 'DEF', -15)
J(st, 'Delivery Note', 'ডেলিভারি নোট', [('5010', 15 * 7400, C(GO), '15 × Office desk', '15 × অফিস ডেস্ক'), ('1540', -15 * 7400)])

g2_net = 15 * DESK_PRICE
g2_vat = r2(g2_net * VAT)
st = step('2026-09-12', 'q3', ('Sales invoice', 'বিক্রয় ইনভয়েস'),
  ('Invoice the second order', 'দ্বিতীয় অর্ডারের ইনভয়েস'),
  (f'Invoice ৳{g2_net:,.0f} + VAT ৳{g2_vat:,.0f} = ৳{g2_net+g2_vat:,.0f}, due 12 October.',
   f'ইনভয়েস ৳{g2_net:,.0f} + ভ্যাট ৳{g2_vat:,.0f} = ৳{g2_net+g2_vat:,.0f}, পরিশোধের শেষ তারিখ 12 অক্টোবর।'),
  'Sales → Invoice Against Sales Delivery', None)
J(st, 'Sales Invoice', 'বিক্রয় ইনভয়েস', [('1200', g2_net + g2_vat, C(GO)), ('4010', -g2_net, None, '15 × Office desk', '15 × অফিস ডেস্ক'), ('2150', -g2_vat, None, 'Output VAT 15%', 'আউটপুট ভ্যাট 15%')])
VATL(st, 'out', g2_net, g2_vat, 'Sales Invoice', GO)

# ======================================================== Q4
st = step('2026-10-15', 'q4', ('Customer payment with bank charge', 'ব্যাংক চার্জসহ গ্রাহকের পেমেন্ট'),
  ('Green Office pays part of the second invoice', 'গ্রিন অফিস দ্বিতীয় ইনভয়েসের কিছু অংশ দিল'),
  ('Green Office transfers ৳100,000. The bank keeps ৳100 as its charge, so ৳99,900 reaches the account.',
   'গ্রিন অফিস ৳100,000 ট্রান্সফার করল। ব্যাংক ৳100 চার্জ রেখে দিল, তাই হিসাবে এল ৳99,900।'),
  'Sales → Customer Payments (Bank Charge: 100)',
  ('The customer is credited with the full ৳100,000 they paid; the charge is Nodi\'s expense. The rest of the invoice stays open.',
   'গ্রাহক যে পুরো ৳100,000 দিয়েছেন, তা তাঁর হিসাবে জমা হয়; চার্জটি নদীর খরচ। ইনভয়েসের বাকি অংশ খোলা থাকে।'))
J(st, 'Customer Payment', 'গ্রাহকের পেমেন্ট', [('1060', 99900), ('5690', 100, None, 'Bank charge', 'ব্যাংক চার্জ'), ('1200', -100000, C(GO))])

PB = 'Padma Bank Ltd.'
pb_net = 40 * DESK_PRICE
pb_vat = r2(pb_net * VAT)
st = step('2026-11-10', 'q4', ('Direct invoice on credit', 'বাকিতে সরাসরি ইনভয়েস'),
  ('The big order: Padma Bank', 'বড় অর্ডার: পদ্মা ব্যাংক'),
  (f'Padma Bank Ltd. buys 40 desks for its new branches. Invoice ৳{pb_net:,.0f} + VAT ৳{pb_vat:,.0f} = ৳{pb_net+pb_vat:,.0f}.',
   f'পদ্মা ব্যাংক লিমিটেড নতুন শাখাগুলোর জন্য 40টি ডেস্ক কিনল। ইনভয়েস ৳{pb_net:,.0f} + ভ্যাট ৳{pb_vat:,.0f} = ৳{pb_net+pb_vat:,.0f}।'),
  'Sales → Direct Invoice', None)
MOVE(st, 'DESK', 'DEF', -40)
J(st, 'Delivery Note', 'ডেলিভারি নোট', [('5010', 40 * 7400, C(PB), '40 × Office desk', '40 × অফিস ডেস্ক'), ('1540', -40 * 7400)])
J(st, 'Sales Invoice', 'বিক্রয় ইনভয়েস', [('1200', pb_net + pb_vat, C(PB)), ('4010', -pb_net, None, '40 × Office desk', '40 × অফিস ডেস্ক'), ('2150', -pb_vat, None, 'Output VAT 15%', 'আউটপুট ভ্যাট 15%')])
VATL(st, 'out', pb_net, pb_vat, 'Sales Invoice', PB)

st = step('2026-11-20', 'q4', ('Journal entry: bad debt write-off', 'জার্নাল এন্ট্রি: কুঋণ অবলোপন'),
  ('Lake View Hotel closes down', 'লেক ভিউ হোটেল বন্ধ হয়ে গেল'),
  (f'Lake View Hotel shuts and its owner cannot be traced. The ৳{lv_net+lv_vat:,.0f} it owes will never be paid, so Nodi writes it off.',
   f'লেক ভিউ হোটেল বন্ধ হয়ে গেছে, মালিকের খোঁজ নেই। তাদের ৳{lv_net+lv_vat:,.0f} দেনা আর কখনো আদায় হবে না, তাই নদী তা অবলোপন করল।'),
  'Banking and General Ledger → Journal Entry (counterparty: Lake View Hotel), then Sales → Allocate Customer Payments or Credit Notes',
  ('When a journal line uses the receivables account, FA asks which customer it belongs to, so the customer\'s balance falls too. Allocate the journal to the invoice to close it. Ask your tax adviser whether the VAT on a bad debt can be reclaimed; here it is written off with the rest.',
   'জার্নাল লাইনে প্রাপ্য হিসাব ব্যবহার করলে FA জিজ্ঞেস করে এটি কোন গ্রাহকের, ফলে গ্রাহকের বকেয়াও কমে। ইনভয়েস বন্ধ করতে জার্নালটি ইনভয়েসে অ্যালোকেট করুন। কুঋণের ভ্যাট ফেরত পাওয়া যায় কিনা কর উপদেষ্টাকে জিজ্ঞেস করুন; এখানে বাকিটার সাথে তা-ও অবলোপন করা হয়েছে।'))
J(st, 'Journal Entry', 'জার্নাল এন্ট্রি', [('5620', lv_net + lv_vat), ('1200', -(lv_net + lv_vat), C(LV))])

SAL = 25000
st = step('2026-11-30', 'q4', ('Bank payment', 'ব্যাংক পেমেন্ট'),
  ('Salaries for January to November', 'জানুয়ারি থেকে নভেম্বরের বেতন'),
  (f'Staff salaries are ৳{SAL:,} a month. To keep the story short, the eleven monthly payments from January to November are shown here as one: 11 × ৳{SAL:,} = ৳{11*SAL:,}.',
   f'কর্মীদের মাসিক বেতন ৳{SAL:,}। গল্প ছোট রাখতে জানুয়ারি থেকে নভেম্বরের এগারোটি মাসিক পেমেন্ট এখানে একসাথে দেখানো হলো: 11 × ৳{SAL:,} = ৳{11*SAL:,}।'),
  'Banking and General Ledger → Payments',
  ('In real life enter one payment each month. FA has no payroll module; salaries are bank payments to the wages account.',
   'বাস্তবে প্রতি মাসে একটি করে পেমেন্ট দিন। FA-তে পে-রোল মডিউল নেই; বেতন হলো বেতন হিসাবে ব্যাংক পেমেন্ট।'))
J(st, 'Bank Payment', 'ব্যাংক পেমেন্ট', [('5410', 11 * SAL, None, 'Salaries Jan–Nov', 'বেতন জানুয়ারি–নভেম্বর'), ('1060', -11 * SAL)])

st = step('2026-12-15', 'q4', ('Customer payment', 'গ্রাহকের পেমেন্ট'),
  ('Padma Bank pays in full', 'পদ্মা ব্যাংক পুরো টাকা দিল'),
  (f'Padma Bank pays the whole ৳{pb_net+pb_vat:,.0f} by bank transfer.', f'পদ্মা ব্যাংক ব্যাংক ট্রান্সফারে পুরো ৳{pb_net+pb_vat:,.0f} দিল।'),
  'Sales → Customer Payments', None)
J(st, 'Customer Payment', 'গ্রাহকের পেমেন্ট', [('1060', pb_net + pb_vat), ('1200', -(pb_net + pb_vat), C(PB))])

# ======================================================== year end
st = step('2026-12-31', 'ye', ('Bank deposit', 'ব্যাংক জমা'),
  ('Interest from the bank', 'ব্যাংক থেকে সুদ'),
  ('The bank statement shows ৳2,500 interest earned on the current account.',
   'ব্যাংক স্টেটমেন্টে চলতি হিসাবে অর্জিত ৳2,500 সুদ দেখা গেল।'),
  'Banking and General Ledger → Deposits',
  ('Check the bank statement against FA before closing the year: Banking and General Ledger → Reconcile Bank Account.',
   'বছর বন্ধের আগে ব্যাংক স্টেটমেন্ট FA-এর সাথে মিলিয়ে নিন: Banking and General Ledger → Reconcile Bank Account।'))
J(st, 'Bank Deposit', 'ব্যাংক জমা', [('1060', 2500), ('4440', -2500)])

st = step('2026-12-31', 'ye', ('Journal entry: accrual', 'জার্নাল এন্ট্রি: বকেয়া খরচ'),
  ('December salaries are due but unpaid', 'ডিসেম্বরের বেতন বকেয়া'),
  (f'December salaries of ৳{SAL:,} will be paid on 5 January 2027. They are a cost of 2026, so they are booked now.',
   f'ডিসেম্বরের ৳{SAL:,} বেতন দেওয়া হবে 5 জানুয়ারি 2027-এ। এটি 2026-এর খরচ, তাই এখনই বুক করা হলো।'),
  'Banking and General Ledger → Journal Entry',
  ('An accrual books a cost in the period it belongs to, before the money moves. In January the payment debits Accrued Wages, not the expense.',
   'বকেয়া খরচের এন্ট্রি টাকা দেওয়ার আগেই খরচটিকে সঠিক সময়ে বুক করে। জানুয়ারিতে পেমেন্টের সময় খরচ নয়, বকেয়া বেতন হিসাব ডেবিট হবে।'))
J(st, 'Journal Entry', 'জার্নাল এন্ট্রি', [('5410', SAL, None, 'December salaries', 'ডিসেম্বরের বেতন'), ('2210', -SAL)])

st = step('2026-12-31', 'ye', ('Journal entry: prepaid to expense', 'জার্নাল এন্ট্রি: অগ্রিম থেকে খরচে'),
  ('Six months of insurance used up', 'ছয় মাসের বীমা ব্যবহৃত'),
  ('Of the ৳60,000 insurance paid in July, six months (July–December) belong to 2026: ৳30,000.',
   'জুলাইয়ে দেওয়া ৳60,000 বীমার মধ্যে ছয় মাস (জুলাই–ডিসেম্বর) 2026-এর: ৳30,000।'),
  'Banking and General Ledger → Journal Entry',
  ('The used part moves from the prepaid asset to expense. The other ৳30,000 stays in 1400 for 2027. FA\'s Revenue / Costs Accruals screen can spread such amounts month by month for you.',
   'ব্যবহৃত অংশ অগ্রিম সম্পদ থেকে খরচে যায়। বাকি ৳30,000 2027-এর জন্য 1400-এ থাকে। FA-এর Revenue / Costs Accruals স্ক্রিন এমন অঙ্ক মাসে মাসে ভাগ করে দিতে পারে।'))
J(st, 'Journal Entry', 'জার্নাল এন্ট্রি', [('5685', 30000, None, 'Insurance Jul–Dec 2026', 'বীমা জুলাই–ডিসেম্বর 2026'), ('1400', -30000)])

dep_m = 600000 * 0.20 / 12
st = step('2026-12-31', 'ye', ('Depreciation', 'অবচয়'),
  ('Depreciate the van', 'ভ্যানের অবচয়'),
  (f'Straight-line at 20% a year is ৳{dep_m:,.0f} a month. FA starts in the month after the asset\'s depreciation start date, here the purchase date of 31 January, so February–December is 11 months: ৳{11*dep_m:,.0f}.',
   f'বছরে 20% সরলরৈখিক হারে মাসে ৳{dep_m:,.0f}। FA সম্পদের অবচয় শুরুর তারিখের (এখানে ক্রয়ের তারিখ, 31 জানুয়ারি) পরের মাস থেকে শুরু করে, তাই ফেব্রুয়ারি–ডিসেম্বর 11 মাস: ৳{11*dep_m:,.0f}।'),
  'Fixed Assets → Process Depreciation',
  ('FA writes a journal entry: the depreciation cost account is debited and the depreciation/disposal account (accumulated depreciation) is credited. The van\'s book value falls to ৳490,000.',
   'FA একটি জার্নাল এন্ট্রি লেখে: অবচয় খরচ হিসাব ডেবিট আর অবচয়/নিষ্পত্তি হিসাব (পুঞ্জীভূত অবচয়) ক্রেডিট হয়। ভ্যানের বইমূল্য নেমে দাঁড়ায় ৳490,000।'))
J(st, 'Journal Entry', 'জার্নাল এন্ট্রি', [('5660', 11 * dep_m, None, 'Depreciation Feb–Dec', 'অবচয় ফেব্রুয়ারি–ডিসেম্বর'), ('1845', -11 * dep_m)])

ASSET_COST = 600000
DEPR = 11 * dep_m
