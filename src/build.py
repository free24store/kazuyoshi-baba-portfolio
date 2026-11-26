"""index.src.html（編集用）→ portfolio/index.html（古いiOSでも動く形に変換して出力）"""
import re, subprocess, sys, pathlib
SRC = pathlib.Path(__file__).with_name("index.src.html")
OUT = pathlib.Path(__file__).parent.parent / "portfolio" / "index.html"
ESB = "npx esbuild"
POLY = r"""/* 古いiOS向けの補助 */
if (!String.prototype.replaceAll) String.prototype.replaceAll = function (a, b) { return this.split(a).join(b); };
if (!window.IntersectionObserver) window.IntersectionObserver = function (cb) {
  this.observe = function (el) { setTimeout(function () { cb([{ isIntersecting: true, target: el }]); }, 60); };
  this.unobserve = function () {}; this.disconnect = function () {};
};
"""
h = SRC.read_text()
blocks = list(re.finditer(r"<script>\n?(.*?)</script>", h, re.S))
main = blocks[-1]
js = main.group(1)
res = subprocess.run(ESB.split() + ["--loader=js", "--target=safari11", "--charset=utf8"], input=js, capture_output=True, text=True)
if res.returncode: print(res.stderr); sys.exit(1)
out = h[:main.start()] + "<script>\n" + POLY + res.stdout + "</script>" + h[main.end():]
OUT.write_text(out)
print("built", OUT, len(out))
