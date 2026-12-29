"""What a tool needs to be found and shared (Cory, 2026-12-28). build_site.py calls both functions; tools/ is not touched.

page()     the full-screen page, /tools/<id>/<id>: names the tool's main page as the one search engines should list,
           carries the title, words and picture a shared link shows, and has a small link back to the tool's page.
           The link shows only on curioclass.org in a window of its own: never in an embed, a download or offline. It
           takes a corner or edge with no control and no words under it, stays away when there is none, and goes at the
           first tap or key in the tool, so it never sits on top of the work.
picture()  the 1200x630 picture a shared link shows, made from the tool's card art (preview.svg).

    python -X utf8 scripts/tool_share.py --self-test
"""
import base64, io, re, sys
from html import escape

from PIL import Image, ImageDraw

SIZE = (1200, 630)
SHOT = (944, 590)  # the card art is 16:10
BACK = '''<a id="curio-back" href="{url}" hidden style="all:initial;position:fixed;z-index:2147483647;\
box-sizing:border-box;padding:9px 14px;white-space:nowrap;border-radius:999px;background:#fff;color:#1d1b20;border:1.5px solid #1d1b20;\
font:600 14px/1.2 system-ui,sans-serif;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.25)">More free tools</a>
<script>
(function () {{
  var a = document.getElementById('curio-back');
  if (window.top !== window || !/(^|\\.)curioclass\\.org$/.test(location.hostname)) {{ a.remove(); return; }}
  var USED = 'button,a,input,select,textarea,label,summary,svg,canvas,[role],[tabindex],[draggable],[onclick],h1,h2,h3,p,li,td';
  function free(x, y, w, h) {{  // nothing to press, read or drag under this box, and room around it for a thumb
    for (var i = x - 8; i <= x + w + 8; i += 8) for (var j = y - 8; j <= y + h + 8; j += 6) {{
      if (i < 0 || j < 0 || i >= innerWidth || j >= innerHeight) continue;
      var e = document.elementFromPoint(i, j), u = e && e.closest(USED);
      if (u && u !== document.body && u !== document.documentElement && u.getAttribute('role') !== 'main') return false;
      if (e && getComputedStyle(e).cursor !== 'auto' && getComputedStyle(e).cursor !== 'default') return false;
      if (e && [].some.call(e.childNodes, function (n) {{ return n.nodeType === 3 && n.data.trim(); }})) return false;
    }}
    return true;
  }}
  function place() {{
    if (!a.isConnected) return;
    a.style.left = '-999px'; a.style.top = '0'; a.hidden = false;
    var w = a.offsetWidth, h = a.offsetHeight, r = document.documentElement.clientWidth - w - 10, b = innerHeight - h - 10;
    var spot = [[10, b], [r, b], [r / 2 + 5, b], [r, 10], [r / 2 + 5, 10], [10, 10]].find(function (s) {{ return free(s[0], s[1], w, h); }});
    if (!spot) {{ a.hidden = true; return; }}
    a.style.left = spot[0] + 'px'; a.style.top = spot[1] + 'px';
  }}
  addEventListener('load', function () {{ setTimeout(place, 700); }});
  addEventListener('resize', place); addEventListener('scroll', place, {{passive: true, capture: true}});
  function away(e) {{
    if (e.target === a || e.key === 'Tab' || e.key === 'Shift') return;
    a.remove(); removeEventListener('pointerdown', away, true); removeEventListener('keydown', away, true);
  }}
  addEventListener('pointerdown', away, true); addEventListener('keydown', away, true);
  addEventListener('beforeprint', function () {{ a.remove(); }});
}})();
</script>
<style>#curio-back[hidden]{{display:none!important}}#curio-back:focus-visible{{outline:3px solid #1d1b20!important;outline-offset:3px!important}}</style>
'''


def page(html, base, url, title, words, image, alt):
    """The bundled tool page as served. base: https://curioclass.org; url: the tool's main page, /tools/<id>/."""
    head = f'<link rel="canonical" href="{base}{url}">\n' + ''.join(
        f'<meta property="og:{k}" content="{escape(v)}">\n' for k, v in (
            ('site_name', 'Curio Class'), ('type', 'website'), ('title', title), ('description', words), ('url', base + url),
            ('image', base + image), ('image:width', '1200'), ('image:height', '630'), ('image:alt', alt))
    ) + '<meta name="twitter:card" content="summary_large_image">\n'
    i, j = html.find('</head>'), html.rfind('</body>')  # the page's own: the first head end, the last body end
    if not 0 < i < j:
        raise ValueError(f'{url}: the tool page needs </head> and </body>')
    return html[:i] + head + html[i:j] + BACK.format(url=url) + html[j:]


def picture(svg, out):
    """Write the share picture from a preview.svg that wraps a WebP. False when the card art is drawn (no picture inside)."""
    m = re.search(r'data:image/(?:webp|png|jpeg);base64,([A-Za-z0-9+/=]+)', svg)
    if not m:
        return False
    shot = Image.open(io.BytesIO(base64.b64decode(m[1]))).convert('RGB')
    if abs(shot.width / shot.height - 1.6) > .02:
        return False
    shot = shot.resize(SHOT, Image.LANCZOS)
    card = Image.new('RGB', SIZE, shot.resize((1, 1), Image.BOX).getpixel((0, 0)))
    mask = Image.new('L', SHOT, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, SHOT[0] - 1, SHOT[1] - 1), 18, fill=255)
    card.paste(shot, ((SIZE[0] - SHOT[0]) // 2, (SIZE[1] - SHOT[1]) // 2), mask)
    card.save(out, 'JPEG', quality=84, optimize=True)
    return True


def self_test():
    src = '<html><head><title>x</title></head><body><script>var s = "</body>";</script></body></html>'
    got = page(src, 'https://curioclass.org', '/tools/a/', 'A "b"', 'c & d', '/p.jpg', 'e')
    assert got.count('rel="canonical" href="https://curioclass.org/tools/a/"') == 1 and got.index('canonical') < got.index('</head>')
    assert 'A &quot;b&quot;' in got and 'c &amp; d' in got and got.index('var s') < got.index('curio-back') and got.endswith('</body></html>')
    try:
        page('<p>no head</p>', '', '', '', '', '', '')
    except ValueError:
        pass
    else:
        raise AssertionError('a page with no head must stop the build')
    buf, out = io.BytesIO(), io.BytesIO()
    Image.new('RGB', (640, 400), '#345').save(buf, 'WEBP')
    assert picture('data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), out) and Image.open(out).size == SIZE
    assert not picture('<svg><rect/></svg>', io.BytesIO())
    print('tool_share self-test: ok')


if __name__ == '__main__' and '--self-test' in sys.argv:
    self_test()
