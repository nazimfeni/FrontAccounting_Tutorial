/* FrontAccounting Tutorial — language switch, copy buttons, table of contents highlight */
{
  const KEY = 'fa-tut-lang';
  const root = document.documentElement;
  const T = {
    en: { copy: 'Copy', copied: 'Copied', fail: 'Select & copy' },
    bn: { copy: 'কপি', copied: 'কপি হয়েছে', fail: 'সিলেক্ট করে কপি করুন' }
  };

  const lang = () => (root.dataset.lang === 'bn' ? 'bn' : 'en');

  function setLang(l) {
    root.dataset.lang = l;
    root.lang = l;
    try { localStorage.setItem(KEY, l); } catch (e) {}
    document.querySelectorAll('[data-setlang]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.setlang === l)));
    document.querySelectorAll('.copy').forEach(b => { b.textContent = T[l].copy; });
    const t = root.dataset[l === 'bn' ? 'titleBn' : 'titleEn'];
    if (t) document.title = t;
    document.querySelectorAll('button[data-skin]').forEach(b => {
      const name = l === 'bn' ? b.dataset.tBn : b.dataset.tEn;
      b.title = name;
      b.setAttribute('aria-label', name);
    });
  }

  // Colour themes
  const SKIN_KEY = 'fa-tut-skin';
  function setSkin(s) {
    if (s === 'plum') delete root.dataset.skin; else root.dataset.skin = s;
    try { localStorage.setItem(SKIN_KEY, s); } catch (e) {}
    document.querySelectorAll('button[data-skin]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.skin === s)));
  }
  document.querySelectorAll('button[data-skin]').forEach(b => b.addEventListener('click', () => setSkin(b.dataset.skin)));
  setSkin(root.dataset.skin || 'plum');

  document.querySelectorAll('[data-setlang]').forEach(b => b.addEventListener('click', () => setLang(b.dataset.setlang)));

  // Copy buttons on every code block
  document.querySelectorAll('pre').forEach(pre => {
    let box = pre.parentElement;
    if (!box.classList.contains('code')) {
      box = document.createElement('div');
      box.className = 'code';
      pre.replaceWith(box);
      box.appendChild(pre);
    }
    if (pre.dataset.fn) {
      const fn = document.createElement('span');
      fn.className = 'fn';
      fn.textContent = pre.dataset.fn;
      box.classList.add('has-fn');
      box.appendChild(fn);
    }
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'copy';
    b.textContent = T[lang()].copy;
    b.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(pre.innerText);
        b.textContent = T[lang()].copied;
      } catch (e) {
        const r = document.createRange();
        r.selectNodeContents(pre);
        const s = getSelection(); s.removeAllRanges(); s.addRange(r);
        b.textContent = T[lang()].fail;
      }
      setTimeout(() => { b.textContent = T[lang()].copy; }, 1600);
    });
    box.appendChild(b);
  });

  // Highlight the current chapter in the table of contents
  const links = [...document.querySelectorAll('.toc a[href^="#"]')];
  if (links.length && 'IntersectionObserver' in window) {
    const byId = new Map(links.map(a => [a.getAttribute('href').slice(1), a]));
    const spy = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        links.forEach(a => a.classList.remove('on'));
        const a = byId.get(e.target.id);
        if (a) {
          a.classList.add('on');
          // On narrow screens the TOC is a horizontal strip: slide only the strip
          // so the active link is visible. Never use scrollIntoView here, as it
          // also scrolls the page itself back up to the strip.
          const bar = a.parentElement;
          if (getComputedStyle(bar).display === 'flex') {
            const br = bar.getBoundingClientRect(), ar = a.getBoundingClientRect();
            if (ar.left < br.left) bar.scrollLeft += ar.left - br.left - 8;
            else if (ar.right > br.right) bar.scrollLeft += ar.right - br.right + 8;
          }
        }
      });
    }, { rootMargin: '-15% 0px -75% 0px' });
    document.querySelectorAll('section.ch[id]').forEach(s => spy.observe(s));
  }

  // Reading progress bar
  const bar = document.querySelector('.progress');
  if (bar) {
    const upd = () => {
      const h = document.documentElement.scrollHeight - innerHeight;
      bar.style.width = (h > 0 ? (scrollY / h) * 100 : 0) + '%';
    };
    addEventListener('scroll', upd, { passive: true });
    upd();
  }

  // "Expand all" buttons: open or close every <details> in the group named by aria-controls
  document.querySelectorAll('button.xall').forEach(btn => {
    const group = document.getElementById(btn.getAttribute('aria-controls'));
    if (!group) return;
    const items = [...group.querySelectorAll('details')];
    const sync = () => btn.setAttribute('aria-expanded', String(items.every(d => d.open)));
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      items.forEach(d => { d.open = open; });
      sync();
    });
    items.forEach(d => d.addEventListener('toggle', sync));
    btn.hidden = false;
    sync();
  });

  setLang(lang());
}
