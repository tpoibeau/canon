"""Aperçu local approximatif du site Jekyll (sans Jekyll) : écrit _preview/."""
import re, shutil, pathlib
import markdown

root = pathlib.Path(__file__).parent
out = root / "_preview"
shutil.rmtree(out, ignore_errors=True)
out.mkdir()
shutil.copytree(root / "assets", out / "assets")
shutil.copytree(root / "internal", out / "internal")
layout = (root / "_layouts/default.html").read_text()

for src in ["index.html", "project.html", "team.html", "news.md"]:
    text = (root / src).read_text()
    _, fm, body = text.split("---", 2)
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", fm, re.M))
    if src.endswith(".md"):
        body = markdown.markdown(body, extensions=["tables"])
    html = layout.replace("{{ content }}", body)
    html = re.sub(r"\{\{ page\.lang \| default: site\.lang \}\}", "en", html)
    html = html.replace("{{ page.title }}", meta.get("title", ""))
    html = html.replace("{{ page.nav }}", meta.get("nav", ""))
    html = re.sub(r"\{\{ page\.description[^}]*\}\}", "", html)
    html = html.replace("{{ site.baseurl }}/\"", "index.html\"").replace("{{ site.baseurl }}/", "")
    (out / src.replace(".md", ".html")).write_text(html)
print("ok")
