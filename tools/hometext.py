"""Text of the home page. Keep it short: it leads to the other pages and does not repeat them. Closure dates must match notices.py and the map in script.js."""
import casetext,conditions
# name, state, case file, status, public, cleared. Keep these to a sentence or two: the case files and the map have the details
CLOSURES=[
("Harrow Basin","Wyoming","harrow-basin",("Closed through March 31, 2027","Active containment. Awake since March 9."),
 "The basin and its access roads are closed while crews replace fencing and signs. Low-level equipment noise may be heard at night.",
 "There is no equipment. A voice is counting down by one each day and will reach zero on March 9, 2027. Keep back 400 yards, and leave your name in the truck."),
("Lantern Caves","New Mexico","lantern-caves",("Lower level closed","Active containment. One person unaccounted for."),
 "The lower level is closed to protect roosting bats. The upper galleries open each summer for guided tours.",
 "There are no bats. Two people watch Edith Sorrel’s line at all times. It has never gone slack."),
("Cold Ferry Wildlife Refuge","Alaska","cold-ferry",("Closed to aircraft below 2,000 feet","Active containment. Object still in place."),
 "Low-flying aircraft are prohibited all year to protect nesting birds. Visitors may enter on foot or by boat.",
 "The object is at 900 feet, where it has been since 1951. One observer watches it and says good night to it."),
("Saint Orrin Overlook","Utah","saint-orrin",("Open, daylight only","Restricted. Annual check-ins continue."),
 "The ground is uneven and there is no lighting after sunset. In winter, the overlook closes at 4:30 p.m.",
 "After sunset, it faces a different valley. In 2003, fourteen people walked out to it and fifteen came back."),
]
# The list near the top: link, page, public, cleared
TASKS=[
("See what is open today","conditions.html","Roads, trails and hours at each area.","What each site was doing when the night crew went home."),
("Check the weather","weather.html","Current readings and forecasts near each area.","The weather is real. What it does there is another matter."),
("Plan a visit","map.html","A map with directions, parking and what to bring.","A map with everything that the public one leaves out."),
("Report something unusual","report.html","A short form. Every report receives an answer.","A short form. Every report receives an answer, and some of them are true."),
("Read a case file","records.html","Fifteen released records, from 1951 to today.","Fifteen records. We remember approving ten."),
("Bring the children","junior-ranger.html","Activities, a pledge and a wooden badge.","They notice more than we do. Take a pencil."),
("Meet the staff","staff.html","Fourteen people describe their work.","Fourteen people were asked. Fifteen answered."),
("Find out about working here","join.html","What the work is like and how people come to do it.","You cannot apply. You may already have been noticed."),
]
# Places "under observation" in the cleared view. name, state, case file or None, public, cleared
OPEN=[
("Pell Harbor","Maine","pell-harbor","A former lighthouse station with a level harbor path. Open all year, from sunrise to sunset.","The lighthouse was taken down in 1938. Its light is still on, and boats may follow it."),
("Station Island","Michigan","station-island","A small island with one trail and a picnic area. Boats may land after noon.","Not there between dawn and noon. Its one resident is friendly and has not mentioned it."),
("Bitter Fork Trail","West Virginia","bitter-fork","A forest trail with several stream crossings. Allow extra time for the return walk.","Four miles long on the way in and six on the way out. An inspector was gone for two days. It was a day trip."),
("Marrow Swamp","Georgia","marrow-swamp","A raised boardwalk with good views of wading birds, best in the early morning.","A new line of bare footprints leads out of the swamp each month. The latest stopped beside a parked car and waited."),
("Section 40","Kansas","section-40","One square mile of open grassland. Please close every gate behind you.","A telephone rings in an empty field. If it does not stop after twelve rings, be polite and tell her the date."),
("Hollis Gap","Pennsylvania","hollis-gap","A level path along a former railroad, with a historic station. The waiting room is closed for repairs.","The last train left in 1957. One passenger is still waiting, very politely, for the one after it."),
("Tamsen Ridge","Washington","tamsen-ridge","A historic fire lookout above a rainforest, reached by a trail of three miles.","Empty since 1961. It radios in a weather report every evening, for the next day. Tomorrow will be wet."),
("Quill Flat","Texas","quill-flat","Level desert with wide views and a historic boundary marker. Bring plenty of water.","The marker was put back in the right place 31 times. It had never moved. The desert is on its way northeast."),
("Lake Ansel","Minnesota","lake-ansel","A quiet lake surrounded by pine forest. Stay off the ice while warning signs are in place.","An ice hut appears each winter, on ice that cannot hold it, with the stove lit. If you are invited in, say that you are on duty."),
]
ABOUT=[
("The Department of Anomalous Affairs was established in 1947 with nine employees. It works within the U.S. Department of the Interior and manages areas of federal land that need more attention than a typical park or refuge. Some have unstable ground, protected wildlife or historical objects. Others are simply difficult to reach.",
 "The Department was established in 1947 with nine employees, after two things were found that could not be left where they were. It is part of the U.S. Department of the Interior because no one has ever asked a second question about a fence. It recovers what can be moved, guards what cannot, and conceals both."),
("Today it has 235 employees. Crews inspect sites, repair trails and fences, preserve objects and keep maps up to date, while other staff answer questions from the public and review every report that the Department receives.",
 "Today it has 235 employees, plus one. Most of their neighbors believe that they inspect culverts. Several of them do, and the culverts are in excellent condition."),
]
# name, slug, people (public, cleared), public, cleared
OFFICES=[
("Office of the Director","director",("12 people","12 people"),"Sets policy, approves closures and coordinates the work of the other offices. It also prepares the budget and keeps the Department’s official files.","Approves every containment order and decides what is never mentioned again. One file has been signed out since 2014."),
("Field Operations","field-operations",("118 people","118 people, counted twice daily"),"Inspects sites and maintains fences, signs, trails and access roads. It is the largest office, with crews in every region of the country.","Arrives first and stays. The longest assignment began in August 1951 and has been handed from one person to the next ever since."),
("Recovery and Collections","recovery-and-collections",("32 people","32 people"),"Collects, repairs and stores objects of historical interest found on federal land. Its storage rooms hold 419 objects, each inspected daily.","Removes what can be moved and stores each item in its own room, facing the wall. Three of the rooms lock from the inside."),
("Survey and Mapping","survey-and-mapping",("26 people","26 people, plus one"),"Measures land, checks boundaries and publishes maps for visitors. Its archive holds surveys dating to 1947.","Draws two maps of every place and publishes the first. The key to the second is kept on Edith Sorrel’s desk."),
("Public Information","public-information",("16 people","16 people, all persuasive"),"Answers questions, issues notices and reviews records for release. In 2026 it responded to 1,204 reports from the public.","Explains things until people stop asking. The second telephone on June Whitlock’s desk is not connected. It has rung seven times."),
("Visitor Services","visitor-services",("19 people","19 people, each asked for by name"),"Helps visitors before, during and after a visit by returning lost property, providing maps and carrying out visitor surveys. Opens January 4, 2027.","Looks after everyone who came back different. The waiting room is for people who have not come back yet."),
("Facilities and Grounds","facilities-and-grounds",("12 people","12 people, all carrying chalk"),"Looks after buildings, heating, keys and supplies at headquarters and at field sites. Opens January 4, 2027.","Looks after a building that has more rooms than it was given. The new ones arrive already painted."),
]
REPORTING=[
("Stop and keep your distance","Do not touch, move or name the item. Keep children and pets close to you.","Do not touch, move or name the item. If it already has a name, do not ask how you know it."),
("Leave the way you came","Walk back along the same route and remain on marked trails. Do not return to take a photograph.","Leave by the route you entered. If that route no longer exists, remain in place and wait for personnel."),
("Check your party","Make sure that everyone is with you, and note the time, the place and what you noticed first.","Count twice, and note the time. If it is 8:17 p.m., say so before anything else."),
("Submit a report","Use the Department’s <a href=\"report.html\">report form</a>. It takes about two minutes to complete. Most reports have an ordinary explanation, and every one receives an answer.","Submit a <a href=\"report.html\">report</a>. An ordinary explanation will be assigned. Please accept it, as it was chosen for you."),
]
READING=[
("case-saint-orrin.html","Saint Orrin missing tour group, 2003","A counting error at a scenic overlook, and the visitor safety rules that followed.","Fourteen people went out, and fifteen came back. None of them is lying."),
("case-lantern-caves.html","Lantern Caves depth measurements, 1974","A survey of the lower level, and the closure that has been renewed every year since.","Edith Sorrel went down for one last reading. Her line is still tight."),
("oral-history.html","Oral history: Thomas Akana","A retired deputy director remembers forty years of field work.","Forty years, one lamp, and a question that no one had asked."),
("inspector-general.html","Inspector General report, 2026","An independent auditor reviews the Department’s staff, property and spending.","An auditor came to count us, and got it right."),
("annual-report.html","Annual report, 2026","The year in figures, including staff, reports and spending.","The year in figures. None of them add up, and all of them are off by one."),
]
def page(v,rows,latest,records):
    listing=lambda items,cls:f'<ul class="listing {cls}">'+"".join(f"<li>{a}{b}</li>" for a,b in items)+"</ul>"
    head=lambda n,s,extra="":f'<h3>{n}</h3><p class="meta">{s}</p>{extra}'
    def closure(c):
        n,s,slug,st,p,i=c
        return f'<h3><a href="case-{slug}.html">{n}</a></h3><p class="meta">{s}</p>',f'<p class="status{" open" if st[0].startswith("Open") else ""}">{v(*st)}</p><p>{v(p,i)}</p>'
    def open_(o):
        n,s,slug,p,i=o
        return f'<h3><a href="case-{slug}.html">{n}</a></h3><p class="meta">{s}</p>',f"<p>{v(p,i)}</p>"
    R=lambda L:rows([(f"<h3>{a}</h3>",f"<p>{v(p,i)}</p>") for a,p,i in L])
    S=lambda L:'<ol class="steps">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in L)+"</ol>"
    # The greeting is hidden until script.js checks the date. The dates are in script.js
    return f'''
<div class="greeting" id="greeting" hidden>
  <div class="wrap"><p><strong>Happy New Year{v(" from the Department of Anomalous Affairs."," to everyone on duty, and to the one in pencil.")}</strong> {v("Offices reopen on Monday, January 4.","The kettle is on at every site.")} <a href="notices.html#n-2027-01">{v("View hours","See how the night went")}</a></p></div>
</div>
<section class="hero">
  <div class="wrap">
    <img src="assets/seal.webp" width="840" height="840" alt="Seal of the Department of Anomalous Affairs: a bison on a plain beneath an eclipse over mountains">
    <div>
      <h1>{v("Managing public lands in the national interest","Securing what the public must not find")}</h1>
      <p>{v("The Department of Anomalous Affairs administers areas of federal land that require specialized management, so that the public may safely enjoy the remainder.","The Department locates, secures and conceals extraordinary discoveries on American soil. Closures are attributed to trail maintenance unless otherwise directed.")}</p>
      <a class="button" href="#closures">View current closures</a>
      <p class="motto"><span lang="la">In tenebris laboramus ut lucem protegamus</span><br>We work in the dark to protect the light.</p>
    </div>
  </div>
</section>
<section class="figures">
  <div class="wrap">
    <dl class="stats">
      <div><dt>Year established</dt><dd>1947</dd></div>
      <div><dt>{v("Areas under advisory","Sites under control")}</dt><dd>{v("4","5")}</dd></div>
      <div><dt>{v("Records released","Records made uninteresting")}</dt><dd>{records}</dd></div>
      <div><dt>{v("Requests answered in 2026","Requests denied in 2026")}</dt><dd>{v("164","163")}</dd></div>
    </dl>
  </div>
</section>
<div class="pub nudge simplified"><div class="wrap"><p>Some information on this page has been simplified for the public.</p><button type="button" class="clearlink">Cleared personnel may view the full version</button></div></div>
<div class="int"><div class="wrap">{casetext.countdown()}</div></div>
<section>
  <div class="wrap">
    <h2 id="tasks">I want to…</h2>
    <ul class="tasks">{"".join(f'<li><a href="{h}">{a}</a><p>{v(p,i)}</p></li>' for a,h,p,i in TASKS)}</ul>
  </div>
</section>
<section id="feature" data-feature="{conditions.feature()}" hidden>
  <div class="wrap">
    <h2>{v("Around the country today","One site, this morning")}</h2>
    <div class="feature"></div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="department">About the Department</h2>
    <div class="lede">{"".join(f"<p>{v(p,i)}</p>" for p,i in ABOUT)}</div>
    <p><a href="about.html">Read about the Department</a>, or visit the <a href="memorial.html">memorial wall</a>.</p>
{listing([(f'<h3><a href="office-{s}.html">{n}</a></h3><p class="meta">{v(*k)}</p>',f"<p>{v(p,i)}</p>") for n,s,k,p,i in OFFICES],"offices")}
  </div>
</section>
<section id="closures">
  <div class="wrap">
    <h2>{v("Current closures","Active containment sites")}</h2>
    <p>{v("The following areas are closed or subject to restricted access. Each closure is reviewed at least once a year. Select a name to read the case file.","The following sites are under Department control. A fifth is not listed here, because the public version of this page must not have a gap in it. Personnel must not read this section aloud on site.")}</p>
{rows([closure(c) for c in CLOSURES])}
    <p><a href="map.html">See these on a map</a></p>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="open">{v("Open to visitors","Under observation")}</h2>
    <p>{v("These areas are open to the public. There is no entry fee, and no reservation is needed.","These places are open to the public because closing them would draw attention. Nothing at any of them has harmed anyone. Personnel visit in ordinary clothes.")}</p>
{listing([open_(o) for o in OPEN],"places")}
  </div>
</section>
{latest}<section>
  <div class="wrap">
    <h2 id="reporting">Reporting an unusual discovery</h2>
    <p>{v("If you find something on public land that you cannot explain, you can help by leaving it alone and telling the Department. Follow these steps.","Members of the public often find things before we do. These are the instructions they are given, and the ones who follow them are usually fine.")}</p>
{S(REPORTING)}
    <p><a class="button" href="report.html">Submit a report</a></p>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="reading">From the Reading Room</h2>
    <p>{v("The Department releases records to the public when they are no longer considered sensitive. These are some of the most frequently read.","The Department releases records to the public when they are no longer considered believable. These are the ones people read twice.")}</p>
{rows([(f'<h3><a href="{h}">{t}</a></h3>',f"<p>{v(p,i)}</p>") for h,t,p,i in READING])}
    <p><a href="records.html">Visit the Reading Room</a></p>
  </div>
</section>'''
