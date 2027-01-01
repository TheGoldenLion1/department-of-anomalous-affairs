"""The frame shared by the newer pages: heading, one fact box, On this page menu and the main column."""
def frame(v,parent,crumb,h1,intro,box,facts,toc,body,cls):
    same=lambda p,i:p if p==i else v(p,i)
    side="".join(f'<li><a href="#{k}">{t}</a></li>' for k,t in toc)
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="{parent[0]}">{parent[1]}</a></li><li aria-current="page">{crumb}</li></ol></nav>
    <h1>{h1}</h1>
    <p>{v(*intro)}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual {cls}">
    <div class="panel glance">
      <h2>{box}</h2>
      <dl class="facts">{"".join(f"<div><dt>{a}</dt><dd>{same(p,i)}</dd></div>" for a,p,i in facts)}</dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{side}</ul>
    </nav>
    <div class="office-main">{body}
    </div>
  </div>
</section>'''

import html,json
def saying(v,p,i,who,big=False):
    """A quotation with the speaker's name below it."""
    return f'<figure class="saying{" big" if big else ""}"><blockquote><p>{v("“"+p+"”","“"+i+"”")}</p></blockquote><figcaption>{who}</figcaption></figure>'
def ticks(results,inner):
    """Boxes to tick. script.js counts them on the page and shows a result. Nothing is saved or sent. results: (from this many, public, cleared)"""
    return f'<div data-ticks="{html.escape(json.dumps(results,ensure_ascii=False))}">{inner}</div>'
def tick(label): return f'<label class="opt js" hidden><input type="checkbox" autocomplete="off"><span>{label}</span></label>'
RESULT='<p class="result js" aria-live="polite" hidden></p>'
def picks(label,options,items,counted,noun):
    """A row of buttons that shows some of a list. items have a data-group; counted are the ones in the total. script.js does the work."""
    b="".join(f'<button type="button" data-value="{k}" aria-pressed="{"false" if k else "true"}">{t}</button>' for k,t in options)
    return f'''<div class="picks js" data-picks="{items}" data-counted="{counted}" data-noun="{noun}" hidden><div role="group" aria-label="{label}">{b}</div><p class="meta" role="status"></p></div>'''
