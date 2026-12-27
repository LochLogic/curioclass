/* The "Pick for me" filter on a Supply Closet shelf (Break Box, Brain Breaks).
   Each select in #bb-pick is named for a data attribute on the .bb-card elements. A choice's value is a space separated
   list of values that fit; a select with data-max compares numbers instead (the card's number is at most the choice).
   data-one and data-many on the form are the words for the count. A .bb-group that is a <details> opens while a choice is on. */
(function () {
  var form = document.getElementById('bb-pick'), cards = [].slice.call(document.querySelectorAll('.bb-card'));
  var count = document.getElementById('bb-count');
  form.hidden = false;
  function fits(card) {
    return [].slice.call(form.querySelectorAll('select')).every(function (s) {
      var have = card.dataset[s.name];
      if (!s.value) return true;
      return 'max' in s.dataset ? +have <= +s.value : s.value.split(' ').indexOf(have) >= 0;
    });
  }
  function apply(e) {
    var shown = 0, on = [].some.call(form.querySelectorAll('select'), function (s) { return s.value; });
    cards.forEach(function (c) { var ok = fits(c); c.hidden = !ok; c.classList.remove('bb-picked'); if (ok) shown++; });
    document.querySelectorAll('.bb-group').forEach(function (g) { g.hidden = !g.querySelector('.bb-card:not([hidden])'); if (e && g.tagName === 'DETAILS') g.open = on; });
    count.textContent = shown === 1 ? '1 ' + form.dataset.one + ' fits.' : shown + ' ' + form.dataset.many + ' fit.';
  }
  form.addEventListener('change', apply);
  document.getElementById('bb-reset').addEventListener('click', function (e) { form.reset(); apply(e); });
  document.getElementById('bb-one').addEventListener('click', function () {
    var open = cards.filter(function (c) { return !c.hidden; });
    if (!open.length) { count.textContent = 'Nothing fits. Try "Any" on one of the choices.'; return; }
    apply();
    var c = open[Math.floor(Math.random() * open.length)];
    c.classList.add('bb-picked');
    if (c.closest('details')) c.closest('details').open = true;
    c.scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center'});
    c.querySelector('a').focus({preventScroll: true});
  });
  apply();
})();
