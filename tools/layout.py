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
