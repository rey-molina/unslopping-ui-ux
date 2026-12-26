/* Measure the layout of the page you are looking at.
   Paste into the browser console, or evaluate it with a browser tool.
   Returns { problems, details }. An empty `problems` list means the grid is even.

   A "card" is any large box with rounded corners and its own background.
   Only the outermost ones count. Read-only: nothing on the page changes. */
(() => {
  const px = Math.round;
  const uniq = (list) => [...new Set(list)].sort((a, b) => a - b);
  const name = (el) => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '');
  const skip = 'input, textarea, select, button, a, img, svg, nav, aside, dialog, [role="dialog"]';

  const boxes = [...document.body.querySelectorAll('*')].filter((el) => {
    if (el.matches(skip) || el.closest('nav, aside, dialog, [role="dialog"]')) return false;
    const box = el.getBoundingClientRect(), css = getComputedStyle(el);
    return box.width > 140 && box.height > 60 && css.position !== 'absolute' && css.position !== 'fixed'
      && css.visibility === 'visible' && parseFloat(css.borderTopLeftRadius) >= 4
      && css.backgroundColor !== 'rgba(0, 0, 0, 0)';
  });
  // A rounded shell around the whole app is a frame, not a card
  const frame = (el) => boxes.filter((o) => o !== el && el.contains(o)).length >= 4 && el.getBoundingClientRect().width > innerWidth * 0.6;
  const cards = boxes.filter((el) => !frame(el)).filter((el, _, all) => !all.some((o) => o !== el && o.contains(el)))
    .map((el) => ({ el, box: el.getBoundingClientRect(), radius: px(parseFloat(getComputedStyle(el).borderTopLeftRadius)) }));

  const across = [], down = [], uneven = [];
  for (const a of cards) {
    for (const b of cards) {
      if (a === b) continue;
      const sharedY = Math.min(a.box.bottom, b.box.bottom) - Math.max(a.box.top, b.box.top);
      const sharedX = Math.min(a.box.right, b.box.right) - Math.max(a.box.left, b.box.left);
      const dx = b.box.left - a.box.right, dy = b.box.top - a.box.bottom;
      // Only direct neighbours: nothing else sits between them
      const between = (l, t, r, bt) => cards.some((c) => c !== a && c !== b && c.box.left < r && c.box.right > l && c.box.top < bt && c.box.bottom > t);
      if (sharedY > 20 && dx > 0 && dx < 100 && !between(a.box.right, a.box.top, b.box.left, a.box.bottom)) {
        across.push(px(dx));
        const off = px(a.box.bottom - b.box.bottom);
        if (Math.abs(a.box.top - b.box.top) < 2 && Math.abs(off) > 1) uneven.push(name(a.el) + ' and ' + name(b.el) + ' end ' + Math.abs(off) + 'px apart');
      }
      if (sharedX > 20 && dy > 0 && dy < 100 && !between(a.box.left, a.box.bottom, a.box.right, b.box.top)) down.push(px(dy));
    }
  }

  const title = document.querySelector('main h1, h1');
  const titleX = title ? px(title.getBoundingClientRect().left) : null;
  const cardX = cards.length ? px(Math.min(...cards.map((c) => c.box.left))) : null;
  const details = {
    cards: cards.length,
    gaps: { across: uniq(across), down: uniq(down) },
    radii: uniq(cards.map((c) => c.radius)),
    titleX, cardX,
    textSizes: uniq([...document.body.querySelectorAll('*')].filter((el) => el.offsetParent && [...el.childNodes].some((n) => n.nodeType === 3 && n.data.trim())).map((el) => parseFloat(getComputedStyle(el).fontSize))),
    overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
  };

  const gaps = uniq([...across, ...down]);
  const problems = [];
  if (gaps.length > 1) problems.push('Rule 11: ' + gaps.length + ' different gaps between cards: ' + gaps.join(', ') + 'px');
  if (details.radii.length > 1) problems.push('Rule 15: cards use ' + details.radii.length + ' corner sizes: ' + details.radii.join(', ') + 'px');
  if (titleX !== null && cardX !== null && Math.abs(titleX - cardX) > 1) problems.push('Rule 13: the title starts at ' + titleX + 'px and the cards at ' + cardX + 'px');
  if (uneven.length) problems.push('Rule 14: ' + uneven.join('; '));
  if (details.textSizes.length > 8) problems.push('Rule 17: ' + details.textSizes.length + ' text sizes on one page: ' + details.textSizes.join(', ') + 'px');
  if (details.overflow > 0) problems.push('The page scrolls sideways by ' + details.overflow + 'px');
  return { problems, details };
})();
