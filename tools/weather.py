"""The weather page. The readings are REAL: script.js gets them from the National Weather Service (api.weather.gov), which is free and needs no key.
Each site uses the nearest real weather station. Keep the source line, the safety note and the privacy page true.
The cleared notes are fiction and are chosen by the real weather."""
import html,json
import mappage as M
# site on the map: station, where it is, latitude and longitude for the forecast, cleared notes: any weather, then wet, cold (32 or below) and windy (20 mph or more)
STATIONS={
"harrow":("KRIW","Riverton, Wyoming",43.06,-108.46,dict(any="It is the same weather inside the fence. The sound of it stops at the gate.",wet="It is raining on the basin. The crew says that it waits for the number before it starts again.",cold="The cold does not bother the voice. It has asked whether it bothers the crew.",wind="Strong wind, and the microphones are not picking up any of it.")),
"lantern":("KCNM","Carlsbad, New Mexico",32.34,-104.26,dict(any="It is 56 degrees underground. It is always 56 degrees underground.",wet="Rain at the entrance. An umbrella has been left at the gate, open, facing down.",cold="Cold at the surface. A scarf was put out at the gate this evening and is not there now.",wind="Windy at the surface. The line is not moving.")),
"cold-ferry":("PABE","Bethel, Alaska",60.78,-161.84,dict(any="The object is dry. It has never been anything else.",wet="There is a circle on the ground, thirty feet across, where it is not raining.",cold="No ice on the object. Birds would like to sit on it, and do not.",wind="Strong wind at 900 feet. The object is not aware of this.")),
"saint-orrin":("KBCE","Bryce Canyon, Utah",37.71,-112.15,dict(any="This is the weather in the first valley. After dark, please look out of the other window.",wet="It is raining here and clear over there. The boat is out.",cold="Cold enough to see your breath. Count the breaths.",wind="Windy on the overlook. The lights on the far side are perfectly steady.")),
"lakebed":("KTPH","Tonopah, Nevada",38.06,-117.09,dict(any="One place is damp. This is not because of the weather.",wet="Rain at the lakebed. It is the first time that the rest of it has matched.",cold="The damp place has not frozen.",wind="There is dust everywhere apart from one spot.")),
"pell-harbor":("KRKD","Rockland, Maine",44.06,-69.10,dict(any="Visibility from the lamp room is reported as excellent.",wet="Rain on the harbor. The foundation is dry.",cold="Ice on the harbor wall. There is none on the stairs.",wind="A bad night to be out. The light is brighter for it.")),
"station-island":("KCMX","Hancock, Michigan",47.17,-88.49,dict(any="This is the weather on the lake. The island brings its own.",wet="Rain on the lake. The resident took in the washing ten minutes before it started.",cold="Cold on the lake. The snow on the island’s roof is a different color.",wind="Too rough to cross. The water beside the landing is flat.")),
"bitter-fork":("KEKN","Elkins, West Virginia",38.89,-79.86,dict(any="Accurate for the walk in.",wet="Rain at the trailhead. It is a fine afternoon at mile five, as usual.",cold="Cold at the trailhead. Returning hikers have been carrying their coats.",wind="Branches down on the way in. They are still up on the way out.")),
"marrow-swamp":("KAYS","Waycross, Georgia",31.25,-82.40,dict(any="Good weather for walking, if you are on your way out.",wet="Rain on the swamp. Extra towels have been left.",cold="A cold night. Someone has left a pair of socks with the towel.",wind="Windy. The herons are all facing the same way, and it is not into the wind.")),
"section-40":("KHYS","Hays, Kansas",38.84,-99.27,dict(any="A good evening for hearing things a long way off.",wet="Rain. The sound of dripping is not only coming from above.",cold="The ground is frozen, except in one place about as wide as a well.",wind="Strong wind over the grass. The dial tone can still be heard.")),
"tamsen-ridge":("KUIL","Quillayute, Washington",47.94,-124.56,dict(any="The voice said so yesterday.",wet="The voice said so yesterday, and recommended a hat.",cold="The voice said so yesterday, and recommended two pairs of socks.",wind="The voice said so yesterday. The road was cleared before the tree came down.")),
"quill-flat":("KMRF","Marfa, Texas",30.37,-104.02,dict(any="This is the weather where the desert was this morning.",wet="Rain on the flat. The puddles are moving northeast.",cold="Frost on the marker. It is the only thing here that has been still for long enough.",wind="Windy. Progress is expected to be good.")),
"lake-ansel":("KBJI","Bemidji, Minnesota",47.51,-94.93,dict(any="A pleasant day on the lake, for one reason or another.",wet="Raining on the shore. We could hear it on a tin roof, farther out.",cold="Cold enough for cards.",wind="Windy. If there is smoke, it is going straight up.")),
"hollis-gap":("KAOO","Altoona, Pennsylvania",40.30,-78.32,dict(any="The passenger says that it is good weather for a train.",wet="Rain on the platform. The passenger has offered the ranger the dry end of the bench.",cold="Cold tonight. The stove has been lit early.",wind="Windy. Every so often it sounds like something else, and the passenger looks up.")),
}
ABOUT=[
("Where the readings come from","Temperatures, wind and conditions are taken from the National Weather Service station nearest to each area. Most stations report about once an hour. The numbers are not changed in any way.","The numbers are real. We have not changed them, because we did not have to. Only the notes are ours."),
("How often the page changes","The readings are loaded when you open the page and every fifteen minutes while it stays open. You can also update them yourself.","The readings are loaded every fifteen minutes. If one changes while you are looking at it, that is only the weather."),
("Differences at the site","The nearest station may be many miles away, and weather in mountains and beside large lakes can be very different. Conditions at the site are often cooler or wetter.","The nearest station is as close as we could ask them to put it. Differences at the site are explained in the notes, or in the file."),
]
def page(v):
    pins=rows=""
    for k,n,s,p,c in M.SITES:
        st,where,lat,lon,notes=STATIONS[k]
        x,y=M.G["pts"][k]; i="" if p else " int"
        data=html.escape(json.dumps(dict(name=n,state=s,station=st,where=where,lat=lat,lon=lon,notes=notes,cleared=not p),ensure_ascii=False))
        pins+=f'''
        <g class="wx-pin{i}" data-wx="{k}" transform="translate({x} {y})" aria-hidden="true"><circle class="hit" r="50"/><rect x="-37" y="-24" width="74" height="48" rx="14"/><text y="11">–</text></g>'''
        rows+=f'''
          <tr{' class="int"' if i else ""} data-wx-row="{k}" data-site-info="{data}"><th scope="row"><button type="button" class="wx-pick" aria-pressed="false">{n}</button><span class="rowtext">{s}</span></th><td class="wx-c">Waiting</td><td class="wx-t">–</td></tr>'''
    about="".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in ABOUT)
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>Weather</h1>
    <p>{v("Current readings near each area managed by the Department, taken from the National Weather Service.","Current readings near each site. The weather is real. What it is doing there is another matter.")}</p>
  </div>
</section>
<section class="wxpage">
  <div class="wrap map-wrap">
    <div>
      <p class="wx-bar"><span id="wx-status" role="status">Loading readings. If this message does not change in a few seconds, please reload the page.</span> <button type="button" id="wx-update" hidden><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 8a5.5 5.5 0 1 1-1.7-4M13.5 1.5v3h-3"/></svg>Update</button></p>
      <noscript><p>The readings need JavaScript. Real forecasts are available at <a href="https://www.weather.gov/">weather.gov</a>.</p></noscript>
      <svg class="map-svg" viewBox="0 0 975 610" aria-hidden="true">
        <path class="map-land" d="{M.G["land"]}"/>
        <path class="map-lines" d="{M.G["lines"]}"/>{pins}
      </svg>
      <p class="meta">Degrees Fahrenheit. Select an area to see its last 24 hours and forecast.</p>
      <table class="wx-table">
        <thead><tr><th scope="col">Area</th><th scope="col">Conditions</th><th scope="col">Now</th></tr></thead>
        <tbody>{rows}
        </tbody>
      </table>
    </div>
    <div class="panel" id="wx-panel" aria-live="polite">
      <p class="meta" id="wx-state"></p>
      <h2 id="wx-title">Select an area</h2>
      <div id="wx-detail"><p>Select an area in the list or on the map.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="about-weather">About this weather</h2>
    <p>The readings and forecasts on this page are real and come from the U.S. National Weather Service, which has no connection with this site. The places and the Department are fictional. Do not use this page to make decisions about safety. For real forecasts and warnings, visit <a href="https://www.weather.gov/">weather.gov</a>.</p>
    <ul class="rows">{about}</ul>
    <p>{v('See also <a href="conditions.html">current conditions</a> for roads and trails, and the <a href="map.html">visitor map</a>.','See also the <a href="conditions.html">night report</a>, for the parts that are not weather.')}</p>
  </div>
</section>'''
