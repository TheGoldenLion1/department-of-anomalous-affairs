"""The daily conditions page. script.js shows today's date, the winter (November to March) or summer public line,
and one of five cleared lines, which change each day. Keep hours and seasons in step with the map in script.js."""
import json,html
from layout import frame,picks
# name, state, case file, tag (public, cleared), public (winter, summer), five cleared lines. A public line of None is cleared view only
SITES=[
("Harrow Basin","Wyoming","harrow-basin",("Closed","Counting"),
 ("Closed for trail maintenance. Snow is likely on nearby roads. Follow the signs for the detour, which adds about twenty minutes.","Closed for trail maintenance. Nearby roads are clear. Follow the signs for the detour, which adds about twenty minutes."),
 ("Today’s number was <strong data-count>not recorded</strong>. It was spoken at 3:00 a.m., clearly and without hurry.",["Fence sound. Truck started first time.","Fence sound. Six elk stood along the north side and left when it had finished.","Fence sound. The coffee went cold before anyone remembered it.","Fence sound. The crew talked about dogs until it was light.","Fence sound. Clear night, and so quiet afterward that we could hear the snow settle, or the dust."])),
("Lantern Caves","New Mexico","lantern-caves",("Partly open","Line tight"),
 ("The visitor center is open. Tours of the upper galleries have ended for the season and begin again in June. It is 56 degrees underground.","The visitor center is open. Tours of the upper galleries run from June to September and are often full by late morning. It is 56 degrees underground."),
 ("Line tight. Depth unknown, as it should be. Chapter nine was read aloud, and then the end of chapter eight again, by request.","Line tight. Kettle descaled. One gentle pull at about 2:00 a.m., answered.","Line tight. Both chairs occupied. Three cups were washed up, and the watch has stopped remarking on it.","Line tight. A moth got in, and was named.","Line tight. The crossword was left on the shelf overnight with four across blank. It is not blank now.")),
("Cold Ferry Wildlife Refuge","Alaska","cold-ferry",("Open on foot","No change"),
 ("The river landing is closed by ice until May. Temperatures are well below freezing. Aircraft may not fly below 2,000 feet.","The river landing is open, depending on ice. The ground is soft, and insects are troublesome near the water. Aircraft may not fly below 2,000 feet."),
 ("Object in place. Observer in good spirits. Twelve chairs.","Object in place. Strong wind, which the object did not notice. The observer’s hat has been reported to lost property.","Object in place. The observer wished it good morning out of habit and would like it noted that there was no reply.","Object in place. It rained on everything else.","Object in place. The observer has finished the good book and has started on the other one.")),
("Saint Orrin Overlook","Utah","saint-orrin",("Open until dusk","Count first"),
 ("The path is open from sunrise and closes at 4:30 p.m. Watch for ice beside the railing in the morning.","The path is open from sunrise to dusk. There is no shade, and afternoons are hot. Carry water."),
 ("Path dry. Every party left with the number it came with. The river arrived on time.","Path dry. A family of five was counted as five, twice. One bell was heard after dark.","Path dry. There was a light on the far side and, for the first time this month, a second one beside it.","Path dry. All parties correct. One visitor asked where the bridge was and was told that there is no bridge until later.","Path dry. Nothing on the far side tonight, and it was strange how much we minded.")),
("Dry lakebed","Nevada","lakebed-compass",("","Damp"),None,
 ("The damp spot is still damp. No one went to look. We simply know.","No tracks. The ranger who checks for them left none.","Dry, except for the one place.","A coyote went around it.","Still damp. Someone suggested putting up a sign, and we all asked what it would say.")),
("Pell Harbor","Maine","pell-harbor",("Open","Light on"),
 ("The harbor wall is open from sunrise to sunset. Waves can reach the path in high winds. Stay back from the edge during storms.","The harbor wall is open from sunrise to sunset. Morning fog usually clears by ten. Stone may be wet near the steps."),
 ("Light on at sunset and off at sunrise. Two boats came in by it. Both crews waved.","Light on. The harbormaster’s plate was returned, washed, with the fork on the left.","Light on. Good visibility. It is easiest to see the staircase on nights like this, and hardest to remember that it is not there.","Light on. The bakery sent up two rolls and then, a minute later, a third.","Light on. Heavy rain, and not a drop on the foundation.")),
("Station Island","Michigan","station-island",("Open after noon","Back at noon"),
 ("Boats may land after noon when the lake is calm. Crossings are often canceled in winter because of wind and ice. Check the lake forecast before you leave.","Boats may land after noon, once the fog has cleared. The trail is dry, and the picnic tables are in use on most weekends."),
 ("Arrived at noon. The kettle was already on. There was snow on the roof, and none of it was ours.","Arrived at noon. The resident has a new jam and is not sure what the fruit is called here.","Arrived at noon. Sand on the landing, which is unusual for a lake. It was swept up before we could ask.","Arrived at noon. There was a postcard on the table, face down. We did not turn it over, and were given extra cake.","Arrived at noon. The resident asked what the news was, and looked relieved that it was only ours.")),
("Bitter Fork Trail","West Virginia","bitter-fork",("Open","Longer on the way out"),
 ("The trail is open. Stream crossings are high after rain, and leaves may hide loose rock. Start before noon.","The trail is open. Stream crossings are low. Allow extra time for the return walk."),
 ("Four miles in, six miles out. All parties returned, most of them today.","Four miles in, six miles out. Good afternoon was said twice, to different people, at the same moment.","Four miles in. The party that is still out is not late by its own watches. Their sandwiches are being kept cold.","Four miles in, six miles out. The handrail on the staircase has been polished.","Four miles in, six miles out. Fallen branch at mile two. At mile five, the same branch, thanking us for the warning by way of a small sign.")),
("Marrow Swamp","Georgia","marrow-swamp",("Open","Gate locked at sunset"),
 ("The boardwalk is open from sunrise to sunset. Some sections are being replaced. Boards are slippery in the early morning.","The boardwalk is open from sunrise to sunset. Water is high, and insects are active. Bring repellent."),
 ("Herons: eleven. The towel is on the hook, folded. The next footprints are due on the first.","Herons: nine. The bench was warm before anyone had sat on it.","Herons: twelve. An alligator has been on the bank all day, facing the boardwalk, like someone waiting for a bus.","Herons: ten. A very quiet day. The frogs stopped once, all together, as if for an announcement.","Herons: seven. The rest were behind us.")),
("Section 40","Kansas","section-40",("Open in daylight","Dial tone"),
 ("The south gate is open during daylight. The ground is frozen in the morning and muddy by afternoon. Close every gate behind you.","The south gate is open during daylight. Cattle are present. Storms can arrive quickly, so watch the sky."),
 ("Dial tone present. It is a little clearer than it was. No calls.","Dial tone present. A cow answered it, in a manner of speaking. No calls.","Dial tone present. The fence is sound, and the grass inside it is greener than yesterday. No calls.","Dial tone present. Grass mown around it, by cattle, in a neat circle. No calls.","Dial tone present. One of the crew said hello, which is not allowed, and has apologized. No calls.")),
("Hollis Gap","Pennsylvania","hollis-gap",("Open","Delayed"),
 ("The path is open from sunrise to sunset. It is not plowed, and the bridges freeze before the path does.","The path is open from sunrise to sunset. It is dry and level, and bicycles are welcome. Keep to the right on the bridges."),
 ("No train. The passenger is well, and asked after the ranger’s sister by name.","No train. The passenger has one clue left in the crossword and is saving it.","No train. The stove was lit at 9:00 p.m. and let down at 10:15. The passenger said that it had been a pleasant evening, and it had.","No train. The passenger offered the ranger half a sandwich, which was fresh.","No train. It rained, and the passenger lent out an umbrella. It has been dried and returned.")),
("Tamsen Ridge","Washington","tamsen-ridge",("Open","Tomorrow: as stated"),
 ("The trail is open. Heavy rain is common, and trees may be down across the access road. Turn back if streams are over the bridges.","The trail is open. Bridges are dry by midday. Clear views from the lookout are most likely in the afternoon."),
 ("The 6:00 p.m. report was received and signed for. It was correct about yesterday, too.","The 6:00 p.m. report was received. It was eleven seconds long and recommended a hat.","The 6:00 p.m. report was received. Asked how the view was, it said that it could not complain.","The 6:00 p.m. report was received. It rained at ten past four, as agreed.","The 6:00 p.m. report was received. It said “no change”, and then, after a moment, “good night”.")),
("Quill Flat","Texas","quill-flat",("Open","Under way"),
 ("The road and parking area are open. Days are mild and nights are cold. This is the best season for a visit.","The road and parking area are open. Temperatures are dangerous by late morning. Carry at least one gallon of water for each person."),
 ("Marker in place. Desert has not moved since the last time it did.","Marker in place. The picnic table is now four inches closer to it, and looks pleased.","Marker in place. A steady night. Nothing was spilled.","Marker in place. We parked at nine and had to walk back a little farther than we had walked out.","Marker in place. A tortoise was going the other way, and making good time.")),
("Lake Ansel","Minnesota","lake-ansel",("Open. Stay off the ice","Shore only"),
 ("The shore and parking area are open. Stay off the ice while warning signs are in place, even if it looks solid.","The shore and boat landing are open. A life jacket is required for each person in a boat. The water is cold all year."),
 ("Winter crew lost by nine points. This is considered close.","The binoculars were cleaned. The cards, as far as we could see, had been too.","Nothing to report. It is a lake. It was a very nice evening for it.","The store sent out a pie. The crew ate half, and put the other half at the edge. It is gone, and the plate is on our side.","No cards tonight. The light was on, and we could hear the radio. It was the ball game from some other year.")),
]
LEVELS=[
("Open","The area can be visited during the hours shown on the <a href=\"map.html\">map</a>.","The area can be visited, and closing it would be noticed."),
("Partly open","Some parts of the area are closed or are open only at certain times of year.","The safe half is open."),
("Closed","The area is closed to all visitors. Do not go around gates or barriers.","The gate is for your benefit. It would not stop anything that came from the other side."),
]
# Lake Ansel from April to November, when there is no ice and no hut
ANSEL=["No ice, no hut. The dock has been repaired, and the crew is practicing with cards of its own.","No ice, no hut. Two loons, and a family in a canoe with all of their life jackets on.","No ice, no hut. It is a lake. It was a very nice evening for it.","No ice, no hut. A playing card washed up by the landing. It was the nine we needed in March.","No ice, no hut. Smelled coffee for a minute, over the water. Wrote it down."]
BEFORE=[
("Roads","Many areas are at the end of a long road with no fuel or services. Fill your tank, carry a paper map and tell a friend where you are going and when you expect to be back.","Tell someone where you are going and when you expect to be back. At Bitter Fork Trail, tell them the date as well."),
("Weather","Forecasts are less reliable in mountains, deserts and along large lakes. Carry one more layer than you think you will need, and turn back early if the weather changes.","Forecasts are not very reliable, with one exception. If the crew at Tamsen Ridge is carrying umbrellas, find out why."),
("Daylight","Most areas close at sunset. Work out how long the walk back will take, and start it while there is still plenty of light.","Be back at your vehicle by sunset. If you can see another sunset after that one, stay in the vehicle."),
]
HOW=[
("How conditions are checked","A ranger or site crew looks at the road, the trail and the weather at the start of each day. Conditions are passed to Public Information by radio, and the page is brought up to date.","The night crew writes one line before it goes home. We ask for plain facts. What we get is printed here as it was written, because the person who wrote it was up all night."),
("When conditions change","Weather can change faster than this page. If a sign at the site says something different, follow the sign.","If the site says something different, follow the site."),
]
# The lines are numbered in order, public and then cleared, so that every page shows the same one on the same day
NUMBER={}
for _s in SITES:
    for _c in(["pub"] if _s[4] else [])+["int"]: NUMBER[_s[2],_c]=len(NUMBER)
def js(L): return html.escape(json.dumps(L,ensure_ascii=False))
def feature():
    """One public area a day for the home page. script.js chooses it and adds the real weather. Nevada is left out."""
    import weather,mappage
    keys={"saint-orrin":"saint-orrin","harrow-basin":"harrow","lantern-caves":"lantern"}
    out=[]
    for n,s,slug,tag,pub,cl in SITES:
        if not pub: continue
        st,where=weather.STATIONS[keys.get(slug,slug)][:2]
        out.append(dict(name=n,state=s,slug=slug,tag=tag,pub=pub,int=cl[1] if slug=="harrow-basin" else cl,n=NUMBER[slug,"int"],station=st,where=where,**({"warm":ANSEL} if slug=="lake-ansel" else {})))
    return js(out)
def level(tag):
    """For the buttons: open, limited or closed."""
    return "closed" if tag in("Closed","") else "open" if tag=="Open" else "limited"
def page(v):
    def alt(c,slug,L,warm=None): return f'<span class="{c}" data-n="{NUMBER[slug,c]}" data-alt="{js(L)}"{f""" data-warm="{js(warm)}\"""" if warm else ""}>{L[0]}</span>'
    li=""
    for n,s,slug,(tp,tc),pub,cl in SITES:
        assert pub is None or len(pub)==2
        on=' shut' if tp.startswith(("Closed","Partly")) else ''
        assert slug=="harrow-basin" or len(cl)==5
        text=f"<span class='int'> {cl[0]}</span> "+alt("int",slug,cl[1]) if slug=="harrow-basin" else " "+alt("int",slug,cl,ANSEL if slug=="lake-ansel" else None)
        li+=f'''
        <li{"" if pub else ' class="int"'} data-group="{level(tp)}"><div><h3><a href="case-{slug}.html">{n}</a></h3><p class="meta">{s}</p><p class="tag{on}">{v(tp,tc) if pub else tc}</p></div><p>{alt("pub",slug,pub) if pub else ""}{text}</p></li>'''
    rows=lambda L:'<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in L)+"</ul>"
    body=f'''
      <h2 id="conditions-today">{v("Conditions","Night report")} for <span data-today>today</span></h2>
      <p>{v("Hours are local. Select a name to read more about the area.","One line from each crew, in the order that they were received. They have not been edited.")}</p>
      {picks("Show",[("","All"),("open","Open"),("limited","Open with limits"),("closed","Closed")],".rows.sites>li",".rows.sites>li","areas")}
      <ul class="rows sites">{li}
      </ul>
      <h2 id="levels">What the labels mean</h2>
      {rows(LEVELS)}
      <h2 id="before">Before you set out</h2>
      {rows(BEFORE)}
      <h2 id="how">How this page is prepared</h2>
      {rows(HOW)}
      <p>{v('For longer closures, read the <a href="notices.html">notices</a>. For temperatures and forecasts, see <a href="weather.html">Weather</a>. This page is part of a work of fiction and should not be used to plan a real trip.','For anything that could not be said in one line, read the <a href="notices.html">alerts</a>. For real temperatures, see <a href="weather.html">Weather</a>. This page is part of a work of fiction and should not be used to plan a real trip.')}</p>'''
    return frame(v,("map.html","Map"),"Current conditions","Current conditions",("Roads, trails and weather at areas managed by the Department.","What each site was doing when the night crew went home."),
     "At a glance",[("Updated","Every morning","Every morning, by whoever is still awake"),("Areas listed","13","14"),("Closed","1","1. It is the one that is counting"),("Prepared by","Public Information","Public Information, from the night crews")],
     [("conditions-today",v("Conditions today","Night report")),("levels","What the labels mean"),("before","Before you set out"),("how","How this page is prepared")],body,"conditionspage")
