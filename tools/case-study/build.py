# -*- coding: utf-8 -*-
import sys, datetime
from html import escape as E
from collections import defaultdict, OrderedDict
from story import *
from shots import STEP_SHOTS, REPORT_SHOTS, figures

import os
HERE = os.path.dirname(os.path.abspath(__file__))
# Output: the first argument, or case-study.html at the repository root.
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'case-study.html')
MON_EN = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
MON_BN = 'জানুয়ারি ফেব্রুয়ারি মার্চ এপ্রিল মে জুন জুলাই আগস্ট সেপ্টেম্বর অক্টোবর নভেম্বর ডিসেম্বর'.split()
YE = '2026-12-31'

def bi(en, bn, tag='span', cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} lang="en">{en}</{tag}><{tag}{c} lang="bn">{bn}</{tag}>'
def bt(pair, tag='span', cls=''):
    return bi(E(pair[0]), E(pair[1]), tag, cls)
def d(dt):
    y, m, dd = dt.split('-')
    return bi(f'{int(dd)} {MON_EN[int(m)-1]} {y}', f'{int(dd)} {MON_BN[int(m)-1]} {y}')
def money(x, blank=True):
    x = round(x, 2)
    if blank and abs(x) < 0.005:
        return ''
    s = f'{abs(x):,.2f}'
    if s.endswith('.00'):
        s = s[:-3]
    return ('−' if x < 0 else '') + s
def acct_name(a):
    return bt((ACCT[a][0], ACCT[a][1]))
def party_name(p):
    if not p:
        return ''
    t, n = p.split(':', 1)
    bn = (CUSTOMERS if t == 'C' else SUPPLIERS)[n]['bn']
    return bt((n, bn))
def M(path):
    return f'<span class="m">{E(path)}</span>'
def fold(title_en, title_bn, inner, open_=True, cls='fold tbl'):
    o = ' open' if open_ else ''
    return (f'<details class="{cls}"{o}><summary>{bi("Table: " + E(title_en), "সারণি: " + E(title_bn))}</summary>\n'
            f'<div class="scroll">{inner}</div></details>\n')
def xbtn(target, expanded=True):
    return (f'<div class="xall-bar end"><button type="button" class="btn ghost xall" aria-controls="{target}" aria-expanded="{"true" if expanded else "false"}" hidden>'
            '<span class="ex"><span lang="en">Expand all</span><span lang="bn">সব খুলুন</span></span>'
            '<span class="co"><span lang="en">Collapse all</span><span lang="bn">সব বন্ধ করুন</span></span></button></div>\n')
TH = lambda en, bn, cls='': f'<th{" class=%s" % chr(34) + cls + chr(34) if cls else ""}>{bi(en, bn)}</th>'
def th(en, bn, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<th{c}>{bi(en, bn)}</th>'

# ------------------------------------------------------------ balances
bal = defaultdict(float)
dr = defaultdict(float)
cr = defaultdict(float)
for g in B.gl:
    bal[g['acct']] += g['amt']
    if g['amt'] > 0: dr[g['acct']] += g['amt']
    else: cr[g['acct']] -= g['amt']
assert abs(sum(bal.values())) < 0.01
assert abs(bal['1550']) < 0.01 and abs(bal['1530']) < 0.01
profit = -sum(bal[a] for a in ACCT if ACCT[a][2] in 'IC')
# inventory GL == stock valuation
val = defaultdict(float)
for m in B.stock:
    if m['item'] != 'VAN':
        val[ITEMS[m['item']]['inv']] += m['qty'] * m['cost']
for a in ('1510', '1520', '1540'):
    assert abs(val[a] - bal[a]) < 0.01, (a, val[a], bal[a])
# subledgers
cust = defaultdict(float); supp = defaultdict(float)
for g in B.gl:
    if g['acct'] == '1200':
        assert g['party'], g
        cust[g['party'][2:]] += g['amt']
    if g['acct'] == '2100':
        assert g['party'], g
        supp[g['party'][2:]] += g['amt']
assert abs(sum(cust.values()) - bal['1200']) < 0.01
assert abs(sum(supp.values()) - bal['2100']) < 0.01
assets = sum(bal[a] for a in ACCT if ACCT[a][2] == 'A')
liab = -sum(bal[a] for a in ACCT if ACCT[a][2] == 'L')
eq = -sum(bal[a] for a in ACCT if ACCT[a][2] == 'E')
assert abs(assets - (liab + eq + profit)) < 0.01
print('profit', profit, 'assets', assets)

# ------------------------------------------------------------ step html
def journal_table(j):
    rows = []
    tdr = tcr = 0
    for l in j['lines']:
        a, amt = l[0], l[1]
        party = l[2] if len(l) > 2 else None
        memo = (l[3], l[4]) if len(l) > 4 else None
        extra = ''
        if party:
            extra += f'<small>{party_name(party)}</small>'
        if memo:
            extra += f'<small>{bt(memo)}</small>'
        if amt > 0: tdr += amt
        else: tcr -= amt
        rows.append(f'<tr><td class="ac"><code>{a}</code></td><td>{acct_name(a)}{extra}</td>'
                    f'<td class="dr">{money(amt) if amt > 0 else ""}</td><td class="cr">{money(-amt) if amt < 0 else ""}</td></tr>')
    return ('<table class="jr"><thead><tr>' + th('Code', 'কোড') + th('Account', 'হিসাব') + th('Debit ৳', 'ডেবিট ৳', 'dr') + th('Credit ৳', 'ক্রেডিট ৳', 'cr') + '</tr></thead><tbody>'
            + ''.join(rows) + f'</tbody><tfoot><tr><td></td><td>{bi("Total", "মোট")}</td><td class="dr">{money(tdr)}</td><td class="cr">{money(tcr)}</td></tr></tfoot></table>')

def step_html(s):
    h = [f'<div class="step" id="step-{s["n"]}">']
    h.append(f'<div class="step-h"><span class="sn" aria-hidden="true">{s["n"]}</span><div><p class="sd">{bi("Step", "ধাপ")} {s["n"]} · {d(s["date"])} · <span class="chip">{bt(s["kind"])}</span></p>'
             f'<h3>{bt(s["title"])}</h3></div></div>')
    h.append(bt(s['story'], 'p'))
    h.append(f'<p class="fa-path">{bi("In FA:", "FA-তে:")} {M(s["path"])}</p>')
    if s['nogl']:
        h.append(f'<div class="nogl"><b>{bi("No GL entry", "কোনো জিএল এন্ট্রি নেই")}</b>{bt(s["nogl"], "p")}</div>')
    for j in s['journals']:
        en, bn = j['doc']
        h.append(f'<details class="fold tbl" open><summary>{bi("GL entry: " + E(en), "জিএল এন্ট্রি: " + E(bn))}</summary><div class="scroll">{journal_table(j)}</div></details>')
    if s['n'] in STEP_SHOTS:
        h.append(figures(STEP_SHOTS[s['n']]))
    if s['note']:
        h.append(f'<div class="note"><b>{bi("Why", "কেন")}</b>{bt(s["note"], "p")}</div>')
    if s.get('warn'):
        h.append(f'<div class="warn"><b>{bi("FrontAccounting 2.4.20 bug", "FrontAccounting 2.4.20-এর বাগ")}</b>{bt(s["warn"], "p")}</div>')
    h.append('</div>')
    return '\n'.join(h)

CH = OrderedDict([
 ('q1', (('January–March: money in, buying, making', 'জানুয়ারি–মার্চ: টাকা আসা, কেনা, তৈরি করা'),
         ('The company gets its capital and a loan, buys raw materials at home and abroad, buys a van and chairs for resale, makes its first 90 desks and makes its first big sale.',
          'কোম্পানি মূলধন ও ঋণ পায়, দেশ-বিদেশ থেকে কাঁচামাল কেনে, একটি ভ্যান ও পুনঃবিক্রয়ের চেয়ার কেনে, প্রথম 90টি ডেস্ক বানায় এবং প্রথম বড় বিক্রি করে।'))),
 ('q2', (('April–June: collecting and counting', 'এপ্রিল–জুন: আদায় ও গণনা'),
         ('Green Office pays, an advertising bill arrives, a walk-in buyer pays cash, the half-year stock count finds damaged planks, and the first loan instalment falls due.',
          'গ্রিন অফিস পরিশোধ করে, বিজ্ঞাপনের বিল আসে, একজন খুচরা ক্রেতা নগদে কেনেন, ষাণ্মাসিক মজুদ গণনায় নষ্ট তক্তা ধরা পড়ে, আর ঋণের প্রথম কিস্তি আসে।'))),
 ('q3', (('July–September: VAT, a showroom and more sales', 'জুলাই–সেপ্টেম্বর: ভ্যাট, শোরুম ও আরও বিক্রি'),
         ('Insurance is paid in advance, the half-year VAT is settled, a showroom opens, and two more customers buy desks.',
          'অগ্রিম বীমা দেওয়া হয়, ষাণ্মাসিক ভ্যাট পরিশোধ হয়, একটি শোরুম খোলে, আর আরও দুই গ্রাহক ডেস্ক কেনেন।'))),
 ('q4', (('October–December: a big order and a bad debt', 'অক্টোবর–ডিসেম্বর: বড় অর্ডার ও একটি কুঋণ'),
         ('Padma Bank places the biggest order of the year, a hotel customer goes out of business, and the year\'s salaries are booked.',
          'পদ্মা ব্যাংক বছরের সবচেয়ে বড় অর্ডার দেয়, একটি হোটেল গ্রাহক ব্যবসা গুটিয়ে নেয়, আর বছরের বেতন বুক হয়।'))),
 ('ye', (('Year-end adjustments', 'বছর শেষের সমন্বয়'),
         ('Before the reports are run, four entries make sure that 2026 carries exactly its own income and costs.',
          'রিপোর্ট চালানোর আগে চারটি এন্ট্রি নিশ্চিত করে যে 2026 সালে ঠিক এই বছরের আয় ও খরচই থাকে।'))),
])

# ------------------------------------------------------------ reports
def tr(cells):
    return '<tr>' + ''.join(cells) + '</tr>'
def tdn(x, cls='dr'):
    return f'<td class="{cls}">{money(x)}</td>'
def acc_cell(a):
    return f'<td><code>{a}</code> {acct_name(a)}</td>'

used = [a for a in ACCT if dr[a] or cr[a]]

def trial_balance():
    rows = []
    T = [0, 0, 0, 0]
    for a in used:
        b = bal[a]
        bd, bc = (b, 0) if b > 0 else (0, -b)
        T[0] += dr[a]; T[1] += cr[a]; T[2] += bd; T[3] += bc
        rows.append(tr([acc_cell(a), tdn(dr[a]), tdn(cr[a], 'cr'), tdn(bd), tdn(bc, 'cr')]))
    head = '<thead><tr>' + th('Account', 'হিসাব') + th('Period debit ৳', 'সময়কালের ডেবিট ৳', 'dr') + th('Period credit ৳', 'সময়কালের ক্রেডিট ৳', 'cr') + th('Balance debit ৳', 'জের ডেবিট ৳', 'dr') + th('Balance credit ৳', 'জের ক্রেডিট ৳', 'cr') + '</tr></thead>'
    foot = f'<tfoot><tr><td>{bi("Total", "মোট")}</td>{tdn(T[0])}{tdn(T[1], "cr")}{tdn(T[2])}{tdn(T[3], "cr")}</tr></tfoot>'
    assert abs(T[0] - T[1]) < 0.01 and abs(T[2] - T[3]) < 0.01
    return f'<table class="rpt">{head}<tbody>{"".join(rows)}</tbody>{foot}</table>', T

def group_rows(cls_letter, sign):
    """rows grouped by account type, returns (html, total)"""
    out = []
    total = 0
    types = OrderedDict()
    for a in used:
        if ACCT[a][2] == cls_letter:
            types.setdefault((ACCT[a][3], ACCT[a][4]), []).append(a)
    for t, accs in types.items():
        out.append(f'<tr class="grp"><td colspan="2">{bt(t)}</td></tr>')
        st = 0
        for a in accs:
            v = sign * bal[a]
            st += v
            out.append(tr([acc_cell(a), tdn(v)]))
        out.append(f'<tr class="subt"><td>{bi("Total " + E(t[0]), "মোট " + E(t[1]))}</td>{tdn(st)}</tr>')
        total += st
    return ''.join(out), total

def pl_html():
    inc, ti = group_rows('I', -1)
    cost, tc = group_rows('C', 1)
    head = '<thead><tr>' + th('Account', 'হিসাব') + th('Amount ৳', 'টাকা ৳', 'dr') + '</tr></thead>'
    body = (f'<tr class="cls"><td colspan="2">{bi("Income", "আয়")}</td></tr>{inc}<tr class="tot"><td>{bi("Total income", "মোট আয়")}</td>{tdn(ti)}</tr>'
            f'<tr class="cls"><td colspan="2">{bi("Costs", "ব্যয়")}</td></tr>{cost}<tr class="tot"><td>{bi("Total costs", "মোট ব্যয়")}</td>{tdn(tc)}</tr>')
    foot = f'<tfoot><tr><td>{bi("Calculated Return (profit for the year)", "Calculated Return (বছরের মুনাফা)")}</td>{tdn(ti - tc)}</tr></tfoot>'
    assert abs((ti - tc) - profit) < 0.01
    return f'<table class="rpt">{head}<tbody>{body}</tbody>{foot}</table>', ti, tc

def bs_html():
    a, ta = group_rows('A', 1)
    l, tl = group_rows('L', -1)
    e, te = group_rows('E', -1)
    head = '<thead><tr>' + th('Account', 'হিসাব') + th('Amount ৳', 'টাকা ৳', 'dr') + '</tr></thead>'
    body = (f'<tr class="cls"><td colspan="2">{bi("Assets", "সম্পদ")}</td></tr>{a}<tr class="tot"><td>{bi("Total assets", "মোট সম্পদ")}</td>{tdn(ta)}</tr>'
            f'<tr class="cls"><td colspan="2">{bi("Liabilities", "দায়")}</td></tr>{l}<tr class="tot"><td>{bi("Total liabilities", "মোট দায়")}</td>{tdn(tl)}</tr>'
            f'<tr class="cls"><td colspan="2">{bi("Equity", "মালিকানা স্বত্ব")}</td></tr>{e}'
            f'<tr><td>{bi("Calculated Return (profit for the year)", "Calculated Return (বছরের মুনাফা)")}</td>{tdn(profit)}</tr>'
            f'<tr class="tot"><td>{bi("Total equity", "মোট মালিকানা স্বত্ব")}</td>{tdn(te + profit)}</tr>')
    foot = f'<tfoot><tr><td>{bi("Total liabilities and equity", "মোট দায় ও মালিকানা স্বত্ব")}</td>{tdn(tl + te + profit)}</tr></tfoot>'
    return f'<table class="rpt">{head}<tbody>{body}</tbody>{foot}</table>', ta, tl, te

# --- customer / supplier documents, FIFO allocation, ageing
def add_days(dt, n):
    return (datetime.date.fromisoformat(dt) + datetime.timedelta(days=n)).isoformat()
def days_between(a, b):
    return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days

def ledger_docs(acct, prefix, terms_days):
    """per party list of (step, date, doc, amount) where amount + = charges for that ledger"""
    docs = defaultdict(list)
    sign = 1 if acct == '1200' else -1
    for g in B.gl:
        if g['acct'] == acct and g['party'] and g['party'].startswith(prefix):
            name = g['party'][2:]
            key = (g['step'], g['doc'])
            lst = docs[name]
            if lst and (lst[-1][0], lst[-1][2]) == key:
                lst[-1] = (lst[-1][0], lst[-1][1], lst[-1][2], lst[-1][3] + sign * g['amt'])
            else:
                lst.append((g['step'], g['date'], g['doc'], sign * g['amt']))
    return docs

def outstanding(docs):
    """FIFO: positive docs are charges, negative docs reduce the oldest charges"""
    open_ = []
    credit = 0
    for stp, dt, doc, amt in docs:
        if amt > 0: open_.append([stp, dt, doc, amt])
        else: credit += -amt
    for o in open_:
        take = min(o[3], credit)
        o[3] -= take
        credit -= take
    return [o for o in open_ if o[3] > 0.005]

def party_report(acct, prefix, names, bnmap, terms):
    docs = ledger_docs(acct, prefix, 30)
    rows = []
    T = [0, 0, 0]
    for n in names:
        ch = sum(x[3] for x in docs[n] if x[3] > 0)
        cr_ = -sum(x[3] for x in docs[n] if x[3] < 0)
        T[0] += ch; T[1] += cr_; T[2] += ch - cr_
        rows.append(tr([f'<td>{bt((n, bnmap[n]["bn"]))}</td>', tdn(ch), tdn(cr_, 'cr'), tdn(ch - cr_)]))
    head = '<thead><tr>' + th('Name', 'নাম') + th('Charges ৳', 'চার্জ ৳', 'dr') + th('Credits ৳', 'ক্রেডিট ৳', 'cr') + th('Balance ৳', 'বকেয়া ৳', 'dr') + '</tr></thead>'
    foot = f'<tfoot><tr><td>{bi("Total", "মোট")}</td>{tdn(T[0])}{tdn(T[1], "cr")}{tdn(T[2])}</tr></tfoot>'
    bal_tbl = f'<table class="rpt">{head}<tbody>{"".join(rows)}</tbody>{foot}</table>'
    # ageing
    arows = []
    A = [0] * 5
    for n in names:
        bkt = [0] * 4
        for stp, dt, doc, amt in outstanding(docs[n]):
            due = add_days(dt, terms(n))
            od = days_between(due, YE)
            i = 0 if od <= 0 else 1 if od <= 30 else 2 if od <= 60 else 3
            bkt[i] += amt
        if sum(bkt) < 0.005:
            continue
        for i in range(4): A[i] += bkt[i]
        A[4] += sum(bkt)
        arows.append(tr([f'<td>{bt((n, bnmap[n]["bn"]))}</td>'] + [tdn(x) for x in bkt] + [tdn(sum(bkt))]))
    ahead = '<thead><tr>' + th('Name', 'নাম') + th('Current', 'মেয়াদ বাকি', 'dr') + th('1–30 days', '1–30 দিন', 'dr') + th('31–60 days', '31–60 দিন', 'dr') + th('Over 60 days', '60 দিনের বেশি', 'dr') + th('Total ৳', 'মোট ৳', 'dr') + '</tr></thead>'
    afoot = '<tfoot><tr><td>' + bi('Total', 'মোট') + '</td>' + ''.join(tdn(x) for x in A) + '</tr></tfoot>'
    age_tbl = f'<table class="rpt">{ahead}<tbody>{"".join(arows)}</tbody>{afoot}</table>'
    detail = []
    for n in names:
        if not docs[n]:
            continue
        run = 0
        r = []
        for stp, dt, doc, amt in docs[n]:
            run += amt
            r.append(tr([f'<td>{d(dt)}</td>', f'<td><a href="#step-{stp}">{stp}</a></td>', f'<td>{E(doc)}</td>', tdn(amt if amt > 0 else 0), tdn(-amt if amt < 0 else 0, 'cr'), f'<td class="dr">{money(run, False)}</td>']))
        detail.append((n, bnmap[n]['bn'], '<table class="rpt"><thead><tr>' + th('Date', 'তারিখ') + th('Step', 'ধাপ') + th('Document', 'ডকুমেন্ট') + th('Charge ৳', 'চার্জ ৳', 'dr') + th('Credit ৳', 'ক্রেডিট ৳', 'cr') + th('Balance ৳', 'বকেয়া ৳', 'dr') + '</tr></thead><tbody>' + ''.join(r) + '</tbody></table>', run))
    return bal_tbl, age_tbl, detail, T

def inventory_tables():
    cats = OrderedDict()
    for k, it in ITEMS.items():
        if it['inv'] and k != 'VAN':
            cats.setdefault(it['cat'], []).append(k)
    rows = []
    total = 0
    for c, ks in cats.items():
        rows.append(f'<tr class="grp"><td colspan="4">{bt(c)}</td></tr>')
        st = 0
        for k in ks:
            q = qoh(k)
            v = sum(m['qty'] * m['cost'] for m in B.stock if m['item'] == k)
            st += v
            rows.append(tr([f'<td><code>{k}</code> {bt((ITEMS[k]["en"], ITEMS[k]["bn"]))}</td>', f'<td class="dr">{q:,}</td>', tdn(B.avg[k]), tdn(v)]))
        rows.append(f'<tr class="subt"><td colspan="3">{bi("Total " + E(c[0]), "মোট " + E(c[1]))}</td>{tdn(st)}</tr>')
        total += st
    head = '<thead><tr>' + th('Item', 'আইটেম') + th('Quantity', 'পরিমাণ', 'dr') + th('Unit cost ৳', 'একক খরচ ৳', 'dr') + th('Value ৳', 'মূল্য ৳', 'dr') + '</tr></thead>'
    foot = f'<tfoot><tr><td colspan="3">{bi("Total inventory value", "মোট মজুদ মূল্য")}</td>{tdn(total)}</tr></tfoot>'
    valt = f'<table class="rpt">{head}<tbody>{"".join(rows)}</tbody>{foot}</table>'
    lrows = []
    for k, it in ITEMS.items():
        if not it['inv'] or k == 'VAN':
            continue
        cells = [f'<td><code>{k}</code> {bt((it["en"], it["bn"]))}</td>']
        for l in LOCS:
            cells.append(f'<td class="dr">{qoh(k, l):,}</td>')
        cells.append(f'<td class="dr">{qoh(k):,}</td>')
        lrows.append(tr(cells))
    lhead = '<thead><tr>' + th('Item', 'আইটেম') + ''.join(th(v[0], v[1], 'dr') for v in LOCS.values()) + th('Total', 'মোট', 'dr') + '</tr></thead>'
    loct = f'<table class="rpt">{lhead}<tbody>{"".join(lrows)}</tbody></table>'
    # movements
    mrows = []
    for m in B.stock:
        if m['item'] == 'VAN':
            continue
        s = B.steps[m['step'] - 1]
        mrows.append(tr([f'<td>{d(m["date"])}</td>', f'<td><a href="#step-{m["step"]}">{m["step"]}</a></td>', f'<td>{bt(s["kind"])}</td>', f'<td><code>{m["item"]}</code></td>', f'<td>{bt(LOCS[m["loc"]])}</td>', f'<td class="dr">{m["qty"]:+,}</td>', tdn(m['cost'])]))
    mhead = '<thead><tr>' + th('Date', 'তারিখ') + th('Step', 'ধাপ') + th('Movement', 'চলাচল') + th('Item', 'আইটেম') + th('Location', 'লোকেশন') + th('Quantity', 'পরিমাণ', 'dr') + th('Unit cost ৳', 'একক খরচ ৳', 'dr') + '</tr></thead>'
    movt = f'<table class="rpt">{mhead}<tbody>{"".join(mrows)}</tbody></table>'
    return valt, loct, movt, total

def bank_statement(acct):
    rows = []
    run = 0
    for g in B.gl:
        if g['acct'] != acct:
            continue
        s = B.steps[g['step'] - 1]
        run += g['amt']
        rows.append(tr([f'<td>{d(g["date"])}</td>', f'<td><a href="#step-{g["step"]}">{g["step"]}</a></td>', f'<td>{E(g["doc"].split(" (")[0])}</td>', f'<td>{bt(s["title"])}</td>',
                        tdn(g['amt'] if g['amt'] > 0 else 0), tdn(-g['amt'] if g['amt'] < 0 else 0, 'cr'), f'<td class="dr">{money(run, False)}</td>']))
    head = '<thead><tr>' + th('Date', 'তারিখ') + th('Step', 'ধাপ') + th('Type', 'ধরন') + th('Description', 'বিবরণ') + th('Debit ৳', 'ডেবিট ৳', 'dr') + th('Credit ৳', 'ক্রেডিট ৳', 'cr') + th('Balance ৳', 'জের ৳', 'dr') + '</tr></thead>'
    foot = f'<tfoot><tr><td colspan="4">{bi("Closing balance 31 Dec 2026", "সমাপনী জের 31 ডিসেম্বর 2026")}</td>{tdn(dr[acct])}{tdn(cr[acct], "cr")}<td class="dr">{money(run, False)}</td></tr></tfoot>'
    return f'<table class="rpt">{head}<tbody>{"".join(rows)}</tbody>{foot}</table>', run

def tax_tables():
    rows = []
    for v in B.vat:
        if v['kind'] == 'paid':
            continue
        nm = v['party']
        bn = (CUSTOMERS.get(nm) or SUPPLIERS.get(nm))['bn']
        kind = ('Output', 'আউটপুট') if v['kind'] == 'out' else ('Input', 'ইনপুট')
        rows.append(tr([f'<td>{d(v["date"])}</td>', f'<td><a href="#step-{v["step"]}">{v["step"]}</a></td>', f'<td>{E(v["doc"])}</td>', f'<td>{bt((nm, bn))}</td>', f'<td>{bt(kind)}</td>', tdn(v['net']), tdn(v['tax'])]))
    head = '<thead><tr>' + th('Date', 'তারিখ') + th('Step', 'ধাপ') + th('Document', 'ডকুমেন্ট') + th('Name', 'নাম') + th('Type', 'ধরন') + th('Net ৳', 'নিট ৳', 'dr') + th('VAT ৳', 'ভ্যাট ৳', 'dr') + '</tr></thead>'
    det = f'<table class="rpt">{head}<tbody>{"".join(rows)}</tbody></table>'
    on = sum(v['net'] for v in B.vat if v['kind'] == 'out'); ot = sum(v['tax'] for v in B.vat if v['kind'] == 'out')
    inn = sum(v['net'] for v in B.vat if v['kind'] == 'in'); it = sum(v['tax'] for v in B.vat if v['kind'] == 'in')
    paid = sum(v['tax'] for v in B.vat if v['kind'] == 'paid')
    assert abs((ot - it - paid) + bal['2150']) < 0.01
    srows = [tr([f'<td>{bi("Output VAT (sales)", "আউটপুট ভ্যাট (বিক্রয়)")}</td>', tdn(on), tdn(ot)]),
             tr([f'<td>{bi("Input VAT (purchases)", "ইনপুট ভ্যাট (ক্রয়)")}</td>', tdn(inn), tdn(-it)]),
             f'<tr class="subt"><td>{bi("Net VAT for the year", "বছরের নিট ভ্যাট")}</td><td></td>{tdn(ot - it)}</tr>',
             tr([f'<td>{bi("Paid on 15 Jul (January–June)", "15 জুলাই পরিশোধিত (জানুয়ারি–জুন)")}</td>', '<td></td>', tdn(-paid)])]
    shead = '<thead><tr>' + th('', '') + th('Net ৳', 'নিট ৳', 'dr') + th('VAT ৳', 'ভ্যাট ৳', 'dr') + '</tr></thead>'
    sfoot = f'<tfoot><tr><td>{bi("Still owed at 31 Dec (balance of 2150)", "31 ডিসেম্বরে বকেয়া (2150-এর জের)")}</td><td></td>{tdn(ot - it - paid)}</tr></tfoot>'
    summ = f'<table class="rpt">{shead}<tbody>{"".join(srows)}</tbody>{sfoot}</table>'
    return det, summ, ot, it, paid

def gl_accounts():
    out = []
    for a in used:
        run = 0
        r = []
        for g in B.gl:
            if g['acct'] != a:
                continue
            run += g['amt']
            memo = ''
            if g['party']:
                memo = party_name(g['party'])
            elif g['memo']:
                memo = bt(g['memo'])
            r.append(tr([f'<td>{d(g["date"])}</td>', f'<td><a href="#step-{g["step"]}">{g["step"]}</a></td>', f'<td>{E(g["doc"])}</td>', f'<td>{memo}</td>',
                         tdn(g['amt'] if g['amt'] > 0 else 0), tdn(-g['amt'] if g['amt'] < 0 else 0, 'cr'), f'<td class="dr">{money(run, False)}</td>']))
        head = '<thead><tr>' + th('Date', 'তারিখ') + th('Step', 'ধাপ') + th('Type', 'ধরন') + th('Memo / person', 'মেমো / ব্যক্তি') + th('Debit ৳', 'ডেবিট ৳', 'dr') + th('Credit ৳', 'ক্রেডিট ৳', 'cr') + th('Balance ৳', 'জের ৳', 'dr') + '</tr></thead>'
        out.append(f'<details class="glacct"><summary><span><code>{a}</code> {acct_name(a)}</span><span class="gb">{money(bal[a], False)}</span></summary>'
                   f'<div class="scroll"><table class="rpt">{head}<tbody>{"".join(r)}</tbody></table></div></details>')
    return '\n'.join(out)

# ------------------------------------------------------------ assemble
tb, TBT = trial_balance()
plt, TI, TC = pl_html()
bst, TA, TL, TE = bs_html()
cterms = lambda n: 0 if n == 'Walk-in Customer' else 30
c_bal, c_age, c_det, CT = party_report('1200', 'C:', list(CUSTOMERS), CUSTOMERS, cterms)
s_bal, s_age, s_det, ST = party_report('2100', 'S:', list(SUPPLIERS), SUPPLIERS, lambda n: 30)
valt, loct, movt, INVT = inventory_tables()
bank1, B1 = bank_statement('1060')
bank2, B2 = bank_statement('1065')
taxdet, taxsum, OT, IT, PAID = tax_tables()
glh = gl_accounts()
nsteps = len(B.steps)
nglsteps = sum(1 for s in B.steps if s['journals'])
kinds = OrderedDict()
for s in B.steps:
    kinds.setdefault(s['kind'], []).append(s['n'])

def P(n):
    return f'{n:,.0f}'

PARTS = dict(locals())
