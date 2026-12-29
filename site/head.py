"""Writes the page shell so the three pages of a project share one header."""
def page(P, i, body, script):
    n, u, d, mark, tabs, toks = P['name'], P['url'], P['desc'], P['mark'], P['tabs'], P['tokens']
    f, tab, title, og = tabs[i]
    nav = ''.join(f'<a href="{g if g!="index.html" else "./"}"{" aria-current=page" if g==f else ""}>{t}</a>' for g, t, _, _ in tabs)
    loc = u + ('' if f == 'index.html' else f)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{n} | {title}</title><meta name="description" content="{d}">
<meta property="og:type" content="website"><meta property="og:url" content="{loc}"><meta property="og:title" content="{n} | {title}"><meta property="og:description" content="{d}">
<meta property="og:image" content="{u}{og}"><meta property="og:image:width" content="2400"><meta property="og:image:height" content="1254"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,{__import__('urllib.parse').parse.quote(mark)}">
<link rel="stylesheet" href="ui.css"><style>:root{{{toks}}}{P.get('css','')}</style>
</head>
<body>
<header class="bar"><a class="brand" href="./">{mark}{n}</a><nav aria-label="Views">{nav}</nav><a class="code" href="https://github.com/Qurban-data/{n.lower()}">Code on GitHub</a></header>
<main>
{body.strip()}
<footer>{P['foot']}</footer>
</main>
<script src="data.js"></script><script src="ui.js"></script>
<script>
{script.strip()}
</script>
</body>
</html>
'''
