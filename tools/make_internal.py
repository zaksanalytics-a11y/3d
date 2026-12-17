# Builds internal/index.html (staff copy at zaksbuilder.com/internal) from index.html.
# Run after every change to index.html:  python3 tools/make_internal.py
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "index.html").read_text(encoding="utf-8")
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep('<head>\n', '<head>\n<base href="/">\n')
# The staff page is always hidden from search engines, even when the public page is not
if '<meta name="robots"' not in s:
    s = s.replace('<head>\n<base href="/">\n', '<head>\n<base href="/">\n<meta name="robots" content="noindex, nofollow">\n', 1)
rep("<title>Build Studio — Zak&#39;s Building Group</title>", "<title>Build Studio (Internal) — Zak&#39;s Building Group</title>")
rep('Build Studio</span>', 'Build Studio <span style="display:inline-block;margin-left:6px;padding:2px 7px;border-radius:6px;background:#1d2227;color:#fff;font-size:11px;font-weight:700;letter-spacing:.4px;vertical-align:middle">INTERNAL</span></span>')
rep("internal:!1,", "internal:!0,")
# Staff visits are not sent to HubSpot analytics
rep('<!-- Start of HubSpot Embed Code -->\n<script type="text/javascript" id="hs-script-loader" async defer src="//js-na3.hs-scripts.com/342782801.js"></script>\n<!-- End of HubSpot Embed Code -->\n', "")
(root / "internal").mkdir(exist_ok=True)
(root / "internal" / "index.html").write_text(s, encoding="utf-8")
print("internal/index.html written")
