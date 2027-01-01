"""The daily conditions page. script.js shows today's date, the winter (November to March) or summer public line,
and one of three cleared lines, which change each day. Keep hours and seasons in step with the map in script.js."""
import json,html
from layout import frame
# name, state, case file, tag (public, cleared), public (winter, summer), three cleared lines. A public line of None is cleared view only
SITES=[
("Harrow Basin","Wyoming","harrow-basin",("Closed","Counting"),
 ("Closed for trail maintenance. Snow is likely on nearby roads. Follow the signs for the detour, which adds about twenty minutes.","Closed for trail maintenance. Nearby roads are clear. Follow the signs for the detour, which adds about twenty minutes."),
 ("Today’s number was <strong data-count>not recorded</strong>. It was spoken at 3:00 a.m., clearly and without hurry. Fence sound. Truck started first time.",)),
("Lantern Caves","New Mexico","lantern-caves",("Partly open","Line tight"),
 ("The visitor center is open. Tours of the upper galleries have ended for the season and begin again in June. It is 56 degrees underground.","The visitor center is open. Tours of the upper galleries run from June to September and are often full by late morning. It is 56 degrees underground."),
 ("Line tight. Depth unknown, as it should be. Chapter nine was read aloud, and then the end of chapter eight again, by request.","Line tight. Kettle descaled. One gentle pull at about 2:00 a.m., answered.","Line tight. Both chairs occupied. Three cups were washed up, and the watch has stopped remarking on it.")),
("Cold Ferry Wildlife Refuge","Alaska","cold-ferry",("Open on foot","No change"),
 ("The river landing is closed by ice until May. Temperatures are well below freezing. Aircraft may not fly below 2,000 feet.","The river landing is open, depending on ice. The ground is soft, and insects are troublesome near the water. Aircraft may not fly below 2,000 feet."),
 ("Object in place. Observer in good spirits. Twelve chairs.","Object in place. Strong wind, which the object did not notice. The observer’s hat has been reported to lost property.","Object in place. The observer wished it good morning out of habit and would like it noted that there was no reply.")),
("Saint Orrin Overlook","Utah","saint-orrin",("Open until dusk","Count first"),
 ("The path is open from sunrise and closes at 4:30 p.m. Watch for ice beside the railing in the morning.","The path is open from sunrise to dusk. There is no shade, and afternoons are hot. Carry water."),
 ("Path dry. Every party left with the number it came with. The river arrived on time.","Path dry. A family of five was counted as five, twice. One bell was heard after dark.","Path dry. There was a light on the far side and, for the first time this month, a second one beside it.")),
("Dry lakebed","Nevada","lakebed-compass",("","Damp"),None,
 ("The damp spot is still damp. No one went to look. We simply know.","No tracks. The ranger who checks for them left none.","Dry, except for the one place.")),
("Pell Harbor","Maine","pell-harbor",("Open","Light on"),
 ("The harbor wall is open from sunrise to sunset. Waves can reach the path in high winds. Stay back from the edge during storms.","The harbor wall is open from sunrise to sunset. Morning fog usually clears by ten. Stone may be wet near the steps."),
 ("Light on at sunset and off at sunrise. Two boats came in by it. Both crews waved.","Light on. The harbormaster’s plate was returned, washed, with the fork on the left.","Light on. Good visibility. It is easiest to see the staircase on nights like this, and hardest to remember that it is not there.")),
("Station Island","Michigan","station-island",("Open after noon","Back at noon"),
 ("Boats may land after noon when the lake is calm. Crossings are often canceled in winter because of wind and ice. Check the lake forecast before you leave.","Boats may land after noon, once the fog has cleared. The trail is dry, and the picnic tables are in use on most weekends."),
 ("Arrived at noon. The kettle was already on. There was snow on the roof, and none of it was ours.","Arrived at noon. The resident has a new jam and is not sure what the fruit is called here.","Arrived at noon. Sand on the landing, which is unusual for a lake. It was swept up before we could ask.")),
("Bitter Fork Trail","West Virginia","bitter-fork",("Open","Longer on the way out"),
 ("The trail is open. Stream crossings are high after rain, and leaves may hide loose rock. Start before noon.","The trail is open. Stream crossings are low. Allow extra time for the return walk."),
 ("Four miles in, six miles out. All parties returned, most of them today.","Four miles in, six miles out. Good afternoon was said twice, to different people, at the same moment.","Four miles in. The party that is still out is not late by its own watches. Their sandwiches are being kept cold.")),
("Marrow Swamp","Georgia","marrow-swamp",("Open","Gate locked at sunset"),
 ("The boardwalk is open from sunrise to sunset. Some sections are being replaced. Boards are slippery in the early morning.","The boardwalk is open from sunrise to sunset. Water is high, and insects are active. Bring repellent."),
 ("Herons: eleven. The towel is on the hook, folded. The next footprints are due on the first.","Herons: nine. The bench was warm before anyone had sat on it.","Herons: twelve. An alligator has been on the bank all day, facing the boardwalk, like someone waiting for a bus.")),
("Section 40","Kansas","section-40",("Open in daylight","Dial tone"),
 ("The south gate is open during daylight. The ground is frozen in the morning and muddy by afternoon. Close every gate behind you.","The south gate is open during daylight. Cattle are present. Storms can arrive quickly, so watch the sky."),
 ("Dial tone present. It is a little clearer than it was. No calls.","Dial tone present. A cow answered it, in a manner of speaking. No calls.","Dial tone present. The fence is sound, and the grass inside it is greener than yesterday. No calls.")),
("Hollis Gap","Pennsylvania","hollis-gap",("Open","Delayed"),
 ("The path is open from sunrise to sunset. It is not plowed, and the bridges freeze before the path does.","The path is open from sunrise to sunset. It is dry and level, and bicycles are welcome. Keep to the right on the bridges."),
 ("No train. The passenger is well, and asked after the ranger’s sister by name.","No train. The passenger has one clue left in the crossword and is saving it.","No train. The stove was lit at 9:00 p.m. and let down at 10:15. The passenger said that it had been a pleasant evening, and it had.")),
("Tamsen Ridge","Washington","tamsen-ridge",("Open","Tomorrow: as stated"),
 ("The trail is open. Heavy rain is common, and trees may be down across the access road. Turn back if streams are over the bridges.","The trail is open. Bridges are dry by midday. Clear views from the lookout are most likely in the afternoon."),
 ("The 6:00 p.m. report was received and signed for. It was correct about yesterday, too.","The 6:00 p.m. report was received. It was eleven seconds long and recommended a hat.","The 6:00 p.m. report was received. Asked how the view was, it said that it could not complain.")),
("Quill Flat","Texas","quill-flat",("Open","Under way"),
 ("The road and parking area are open. Days are mild and nights are cold. This is the best season for a visit.","The road and parking area are open. Temperatures are dangerous by late morning. Carry at least one gallon of water for each person."),
 ("Marker in place. Desert has not moved since the last time it did.","Marker in place. The picnic table is now four inches closer to it, and looks pleased.","Marker in place. A steady night. Nothing was spilled.")),
("Lake Ansel","Minnesota","lake-ansel",("Open. Stay off the ice","Shore only"),
 ("The shore and parking area are open. Stay off the ice while warning signs are in place, even if it looks solid.","The shore and boat landing are open. A life jacket is required for each person in a boat. The water is cold all year."),
 ("Winter crew lost by nine points. This is considered close.","The binoculars were cleaned. The cards, as far as we could see, had been too.","Nothing to report. It is a lake. It was a very nice evening for it.")),
]
LEVELS=[
("Open","The area can be visited during the hours shown on the <a href=\"map.html\">map</a>.","The area can be visited, and closing it would be noticed."),
("Partly open","Some parts of the area are closed or are open only at certain times of year.","The safe half is open."),
("Closed","The area is closed to all visitors. Do not go around gates or barriers.","The gate is for your benefit. It would not stop anything that came from the other side."),
]
HOW=[
("How conditions are checked","A ranger or site crew looks at the road, the trail and the weather at the start of each day. Conditions are passed to Public Information by radio, and the page is brought up to date.","The night crew writes one line before it goes home. We ask for plain facts. What we receive is printed below the name of the site, because it was up all night and has earned it."),
("When conditions change","Weather can change faster than this page. If a sign at the site says something different, follow the sign.","If the site says something different, follow the site."),
]
def page(v):
    def alt(c,L): return f'<span class="{c}" data-alt="{html.escape(json.dumps(L,ensure_ascii=False))}">{L[0]}</span>'
    li=""
    for n,s,slug,(tp,tc),pub,cl in SITES:
        assert pub is None or len(pub)==2
        on=' shut' if tp.startswith(("Closed","Partly")) else ''
        text=f"<span class='int'> {cl[0]}</span>" if len(cl)==1 else " "+alt("int",cl)
        li+=f'''
        <li{"" if pub else ' class="int"'}><div><h3><a href="case-{slug}.html">{n}</a></h3><p class="meta">{s}</p><p class="tag{on}">{v(tp,tc) if pub else tc}</p></div><p>{alt("pub",pub) if pub else ""}{text}</p></li>'''
    rows=lambda L:'<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in L)+"</ul>"
    body=f'''
      <h2 id="conditions-today">{v("Conditions","Night report")} for <span data-today>today</span></h2>
      <p>{v("Hours are local. Select a name to read more about the area.","One line from each crew, in the order that they were received. They have not been edited.")}</p>
      <ul class="rows sites">{li}
      </ul>
      <h2 id="levels">What the labels mean</h2>
      {rows(LEVELS)}
      <h2 id="how">How this page is prepared</h2>
      {rows(HOW)}
      <p>{v('For longer closures, read the <a href="notices.html">notices</a>. This page is part of a work of fiction and should not be used to plan a real trip.','For anything that could not be said in one line, read the <a href="notices.html">alerts</a>. This page is part of a work of fiction and should not be used to plan a real trip.')}</p>'''
    return frame(v,("map.html","Map"),"Current conditions","Current conditions",("Roads, trails and weather at areas managed by the Department.","What each site was doing when the night crew went home."),
     "At a glance",[("Updated","Every morning","Every morning, by whoever is still awake"),("Areas listed","13","14"),("Closed","1","1. It is the one that is counting"),("Prepared by","Public Information","Public Information, from the night crews")],
     [("conditions-today",v("Conditions today","Night report")),("levels","What the labels mean"),("how","How this page is prepared")],body,"conditionspage")
