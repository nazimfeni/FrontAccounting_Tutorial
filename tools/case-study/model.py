# -*- coding: utf-8 -*-
"""Story data for the Nodi Furniture case study, and the bookkeeping that
turns it into journals and reports. Posting rules follow FrontAccounting 2.4.20."""
from collections import defaultdict, OrderedDict

DESK_PRICE = 18000
CHAIR_PRICE = 4500
VAT = 0.15

# ---------------------------------------------------------------- accounts
# code: (en, bn, class) class: A L E I C  (asset, liability, equity, income, cost)
ACCT = OrderedDict([
 ('1060', ('Checking Account', 'চলতি ব্যাংক হিসাব', 'A', 'Current Assets', 'চলতি সম্পদ')),
 ('1065', ('Petty Cash', 'ক্ষুদ্র নগদ তহবিল', 'A', 'Current Assets', 'চলতি সম্পদ')),
 ('1200', ('Accounts Receivables', 'প্রাপ্য হিসাব', 'A', 'Current Assets', 'চলতি সম্পদ')),
 ('1400', ('Prepaid Expenses', 'অগ্রিম পরিশোধিত খরচ', 'A', 'Current Assets', 'চলতি সম্পদ')),
 ('1510', ('Inventory', 'মজুদ পণ্য (ট্রেডিং)', 'A', 'Inventory Assets', 'মজুদ সম্পদ')),
 ('1520', ('Stocks of Raw Materials', 'কাঁচামালের মজুদ', 'A', 'Inventory Assets', 'মজুদ সম্পদ')),
 ('1530', ('Stocks of Work In Progress', 'চলমান উৎপাদনের মজুদ', 'A', 'Inventory Assets', 'মজুদ সম্পদ')),
 ('1540', ('Stocks of Finished Goods', 'তৈরি পণ্যের মজুদ', 'A', 'Inventory Assets', 'মজুদ সম্পদ')),
 ('1550', ('Goods Received Clearing account', 'মাল গ্রহণ ক্লিয়ারিং হিসাব', 'A', 'Inventory Assets', 'মজুদ সম্পদ')),
 ('1840', ('Vehicle', 'যানবাহন', 'A', 'Capital Assets', 'স্থায়ী সম্পদ')),
 ('1845', ('Accum. Amort. -Vehicle', 'যানবাহনের পুঞ্জীভূত অবচয়', 'A', 'Capital Assets', 'স্থায়ী সম্পদ')),
 ('2100', ('Accounts Payable', 'প্রদেয় হিসাব', 'L', 'Current Liabilities', 'চলতি দায়')),
 ('2150', ('Sales Tax', 'ভ্যাট (বিক্রয় কর)', 'L', 'Current Liabilities', 'চলতি দায়')),
 ('2210', ('Accrued Wages', 'বকেয়া বেতন', 'L', 'Current Liabilities', 'চলতি দায়')),
 ('2620', ('Bank Loans', 'ব্যাংক ঋণ', 'L', 'Long Term Liabilities', 'দীর্ঘমেয়াদি দায়')),
 ('3350', ('Common Shares', 'শেয়ার মূলধন', 'E', 'Share Capital', 'শেয়ার মূলধন')),
 ('3590', ('Retained Earnings - prior years', 'সংরক্ষিত আয় (আগের বছরগুলো)', 'E', 'Retained Earnings', 'সংরক্ষিত আয়')),
 ('4010', ('Sales', 'বিক্রয়', 'I', 'Sales Revenue', 'বিক্রয় আয়')),
 ('4430', ('Shipping & Handling', 'পরিবহন ও হ্যান্ডলিং আয়', 'I', 'Other Revenue', 'অন্যান্য আয়')),
 ('4440', ('Interest', 'সুদ আয়', 'I', 'Other Revenue', 'অন্যান্য আয়')),
 ('4450', ('Foreign Exchange Gain', 'বৈদেশিক মুদ্রা বিনিময় লাভ', 'I', 'Other Revenue', 'অন্যান্য আয়')),
 ('4500', ('Prompt Payment Discounts', 'দ্রুত পরিশোধে দেওয়া বাট্টা', 'I', 'Other Revenue', 'অন্যান্য আয়')),
 ('4510', ('Discounts Given', 'প্রদত্ত ছাড়', 'I', 'Other Revenue', 'অন্যান্য আয়')),
 ('5010', ('Cost of Goods Sold - Retail', 'বিক্রীত পণ্যের ব্যয়', 'C', 'Cost of Goods Sold', 'বিক্রীত পণ্যের ব্যয়')),
 ('5040', ('Purchase price Variance', 'মজুদ সমন্বয় (ক্রয়মূল্য পার্থক্য)', 'C', 'Cost of Goods Sold', 'বিক্রীত পণ্যের ব্যয়')),
 ('5060', ('Discounts Received', 'প্রাপ্ত বাট্টা', 'C', 'Cost of Goods Sold', 'বিক্রীত পণ্যের ব্যয়')),
 ('5410', ('Wages & Salaries', 'বেতন ও মজুরি', 'C', 'Payroll Expenses', 'বেতন খরচ')),
 ('5615', ('Advertising & Promotions', 'বিজ্ঞাপন ও প্রচার', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
 ('5620', ('Bad Debts', 'অনাদায়ী পাওনা (কুঋণ)', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
 ('5660', ('Amortization Expense', 'অবচয় খরচ', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
 ('5685', ('Insurance', 'বীমা', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
 ('5690', ('Interest & Bank Charges', 'সুদ ও ব্যাংক চার্জ', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
 ('5700', ('Office Supplies', 'অফিস সামগ্রী', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
 ('5760', ('Rent', 'ভাড়া', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
 ('9990', ('Year Profit/Loss', 'চলতি বছরের লাভ/ক্ষতি', 'C', 'General & Administrative expenses', 'সাধারণ ও প্রশাসনিক খরচ')),
])

# ---------------------------------------------------------------- items
ITEMS = OrderedDict([
 ('PLANK', dict(en='Teak plank', bn='সেগুন কাঠের তক্তা', unit='each', cat=('Raw materials', 'কাঁচামাল'), typ=('Purchased', 'ক্রয়কৃত'), inv='1520', price=None)),
 ('HWKIT', dict(en='Hardware kit (hinges, screws)', bn='হার্ডওয়্যার কিট (কবজা, স্ক্রু)', unit='each', cat=('Raw materials', 'কাঁচামাল'), typ=('Purchased', 'ক্রয়কৃত'), inv='1520', price=None)),
 ('DESK', dict(en='Office desk', bn='অফিস ডেস্ক', unit='each', cat=('Finished goods', 'তৈরি পণ্য'), typ=('Manufactured', 'উৎপাদিত'), inv='1540', price=DESK_PRICE)),
 ('CHAIR', dict(en='Office chair', bn='অফিস চেয়ার', unit='each', cat=('Trading goods', 'ট্রেডিং পণ্য'), typ=('Purchased', 'ক্রয়কৃত'), inv='1510', price=CHAIR_PRICE)),
 ('INSTALL', dict(en='Installation service', bn='ইনস্টলেশন সেবা', unit='job', cat=('Services', 'সেবা'), typ=('Service', 'সেবা'), inv=None, price=5000)),
 ('VAN', dict(en='Delivery van', bn='ডেলিভারি ভ্যান', unit='each', cat=('Vehicles', 'যানবাহন'), typ=('Fixed asset', 'স্থায়ী সম্পদ'), inv='1840', price=None)),
])

LOCS = OrderedDict([('DEF', ('Main warehouse', 'প্রধান গুদাম')), ('SHOW', ('Showroom', 'শোরুম'))])

CUSTOMERS = OrderedDict([
 ('Green Office Ltd.', dict(bn='গ্রিন অফিস লিমিটেড', terms=('30 days', '৩০ দিন'), tax=('VAT 15%', 'ভ্যাট ১৫%'))),
 ('Walk-in Customer', dict(bn='খুচরা ক্রেতা', terms=('Cash Only', 'শুধু নগদ'), tax=('VAT 15%', 'ভ্যাট ১৫%'))),
 ('Lake View Hotel', dict(bn='লেক ভিউ হোটেল', terms=('30 days', '৩০ দিন'), tax=('VAT 15%', 'ভ্যাট ১৫%'))),
 ('Padma Bank Ltd.', dict(bn='পদ্মা ব্যাংক লিমিটেড', terms=('30 days', '৩০ দিন'), tax=('VAT 15%', 'ভ্যাট ১৫%'))),
])
SUPPLIERS = OrderedDict([
 ('Sylhet Timber', dict(bn='সিলেট টিম্বার', curr='BDT', tax=('Tax Exempt', 'ভ্যাটমুক্ত'), what=('Teak planks', 'সেগুন তক্তা'))),
 ('Shenzhen Hardware Co.', dict(bn='শেনজেন হার্ডওয়্যার কো.', curr='USD', tax=('Tax Exempt', 'ভ্যাটমুক্ত'), what=('Hardware kits (import)', 'হার্ডওয়্যার কিট (আমদানি)'))),
 ('Dhaka Chair House', dict(bn='ঢাকা চেয়ার হাউস', curr='BDT', tax=('VAT 15%', 'ভ্যাট ১৫%'), what=('Office chairs', 'অফিস চেয়ার'))),
 ('Uttara Motors', dict(bn='উত্তরা মোটরস', curr='BDT', tax=('Tax Exempt', 'ভ্যাটমুক্ত'), what=('Delivery van', 'ডেলিভারি ভ্যান'))),
 ('Prothom Ads', dict(bn='প্রথম অ্যাডস', curr='BDT', tax=('VAT 15%', 'ভ্যাট ১৫%'), what=('Advertising', 'বিজ্ঞাপন'))),
])

# ---------------------------------------------------------------- ledger state
class Book:
    def __init__(self):
        self.steps = []
        self.gl = []          # dict(step, date, doc, acct, amt, party, memo)
        self.stock = []       # dict(step, date, item, loc, qty, cost)
        self.avg = {}         # item -> unit cost
        self.vat = []         # dict(step,date,kind:out/in/paid, net, tax, doc, party)
        self.alloc = []
    def step(self, **kw):
        kw['n'] = len(self.steps) + 1
        kw.setdefault('journals', [])
        kw.setdefault('moves', [])
        self.steps.append(kw)
        return kw

B = Book()

def J(st, doc_en, doc_bn, lines, ref=None):
    """lines: (acct, amount, party, memo_en, memo_bn); amount + = debit"""
    tot = round(sum(l[1] for l in lines), 2)
    assert abs(tot) < 0.005, (st['title'][0], doc_en, tot)
    st['journals'].append(dict(doc=(doc_en, doc_bn), lines=lines))
    for l in lines:
        acct, amt = l[0], l[1]
        assert acct in ACCT, acct
        B.gl.append(dict(step=st['n'], date=st['date'], doc=doc_en, acct=acct, amt=amt,
                         party=l[2] if len(l) > 2 else None,
                         memo=(l[3], l[4]) if len(l) > 4 else None))

def MOVE(st, item, loc, qty, cost=None):
    if cost is None:
        cost = B.avg[item]
    if qty > 0 and item not in ('VAN',):
        # weighted average cost, as FA does
        q0 = qoh(item)
        c0 = B.avg.get(item, 0)
        B.avg[item] = round((q0 * c0 + qty * cost) / (q0 + qty), 4) if q0 + qty else cost
    st['moves'].append((item, loc, qty, cost))
    B.stock.append(dict(step=st['n'], date=st['date'], item=item, loc=loc, qty=qty, cost=cost))

def qoh(item, loc=None):
    return sum(m['qty'] for m in B.stock if m['item'] == item and (loc is None or m['loc'] == loc))

def VATL(st, kind, net, tax, doc, party):
    B.vat.append(dict(step=st['n'], date=st['date'], kind=kind, net=net, tax=tax, doc=doc, party=party))

def r2(x):
    return round(x + 1e-9, 2)
