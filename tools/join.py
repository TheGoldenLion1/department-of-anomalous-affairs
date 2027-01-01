"""The Join page: careers, transfers, recent graduates, veterans and volunteers.
House rule: no application form, no contact details and nothing that asks for personal information.
The note at the top is true and must stay: there are no jobs here."""
from layout import saying,ticks,tick,RESULT
def steps(v,L): return '<ol class="steps">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in L)+"</ol>"
def rows(v,L): return '<ul class="rows">'+"".join(f'<li{"" if p else " class=int"}><h3>{a}</h3><p>{v(p,i) if p else i}</p></li>'.replace("class=int",'class="int"') for a,p,i in L)+"</ul>"
O=lambda s,n:f'<a href="office-{s}.html">{n}</a>'
HIRING=[
("Vacancy","An office tells the Director that a position is open and describes the work. Most vacancies are caused by retirement, and a typical position is filled within three months.","An office tells the Director that a chair is empty. The Director asks how long it has been empty, and whether it has been moved."),
("Referral","Managers in other federal agencies are asked to suggest people who are suited to outdoor or records work. The Department does not advertise.","We look for people who reported something strange, were given a dull answer and did not believe it. We already have a list. It is the same list that we send the dull answers to."),
("Conversation","Two members of staff meet the candidate, usually at the candidate’s current workplace. They describe the position, including the weather, and answer questions.","Two of us go. One talks about fences, and the other watches to see when the candidate stops listening. Then we ask what they saw. Almost everyone begins with, “You will think that this is silly.”"),
("Placement","The candidate is offered a position in one of the seven offices. New staff work beside an experienced colleague for the first month.","The candidate is offered a position. Nobody has ever asked for time to think about it. Several have asked what took us so long."),
("First day","New staff collect their identification, keys and a copy of the <a href=\"handbook.html#first\">employee handbook</a>. The day ends early.","New staff are told the truth after lunch. The day ends early, because people like to call home. They are asked not to say why."),
]
FIELDS=[
("Land and trails",f"Crews maintain fences, gates, signs and paths, and staff the entrances to closed areas. The work is outdoors in all seasons. See {O('field-operations','Field Operations')}.",f"You will stand beside something for 90 days. It will not usually do anything. The skill is in still looking on the ninetieth. See {O('field-operations','Field Operations')}."),
("Surveying and maps",f"Surveyors check boundaries, trails and elevation, and mapmakers keep visitor maps up to date. Training is provided. See {O('survey-and-mapping','Survey and Mapping')}.",f"You will measure things once. If you are the kind of person who likes to check, this is not the office for you. See {O('survey-and-mapping','Survey and Mapping')}."),
("Collections",f"Storage staff inspect and care for objects of historical interest. Patience and good handwriting are useful. See {O('recovery-and-collections','Recovery and Collections')}.",f"You will say good night to a corridor. It helps to have good manners and a poor imagination. See {O('recovery-and-collections','Recovery and Collections')}."),
("Public information",f"Staff answer questions from the public, prepare notices and review older records for release. See {O('public-information','Public Information')}.",f"You will tell the truth to your colleagues and drainage to everybody else. Keep the two in separate drawers. See {O('public-information','Public Information')}."),
("Visitor support",f"Staff help people who are lost, delayed or looking for something that they left behind. See {O('visitor-services','Visitor Services')}.",f"You will wait with people. Some have been gone for an afternoon and some for longer than you have been alive, and they all ask for the same thing first, which is the bathroom. See {O('visitor-services','Visitor Services')}."),
("Buildings and supplies",f"Staff look after offices, field stations, vehicles, keys and heating. See {O('facilities-and-grounds','Facilities and Grounds')}.",f"You will repair a building that has opinions. Bring your own tape measure, and expect to be corrected. See {O('facilities-and-grounds','Facilities and Grounds')}."),
]
YEAR=[
("1 to 3","Headquarters","First aid, radio and records training","First aid, radio, one knot"),
("4 to 6","A visitor area","Trail work and visitor counts","Counting. It is harder than it sounds"),
("7 to 9","Survey or storage","Work beside an experienced colleague","Being quiet in rooms"),
("10 to 12","The trainee’s choice","A short project and report","One question of your own"),
]
VETERANS=[
("Skills that carry over","Navigation, radio work, vehicle maintenance, first aid and shift work are all used every day. The Department gives credit for training that has already been completed.","They can stand a watch. They know that most nights nothing happens, that this is the point, and that you stay awake for it anyway. Our night crews ask for them."),
("Getting settled","Each veteran is paired with a colleague who has also served, for as long as both find it useful. Quiet assignments are available on request.","Each veteran is paired with a colleague who has also served. If something was seen overseas that did not go in the report, it can be told here. It will be believed, written down and given a number. Many people sleep better after the number."),
("Family","Assignments away from home are kept as short as possible, and schedules are published a month ahead.","Schedules are published a month ahead, and we keep to them. People who have already missed enough birthdays are not sent to Station Island."),
]
VOLUNTEER=[
("Bird counts","Volunteers count birds on selected lakes and marshes in spring and fall. Binoculars are provided. The results help to plan seasonal closures.","The counts are real, and so are the birds. We needed somebody to look at the birds, because we never have time."),
("Trail days","Groups clear leaves, paint railings and repair signs on six weekends a year. Gloves, tools and lunch are provided.","Volunteers work only in places that are exactly what they look like. A crew goes out the day before to make sure."),
("Seasonal hosts","Hosts greet visitors at open sites in summer, hand out maps and answer simple questions.","Hosts are told that the area is safe, which it is, and that the closed trail is dull, which it is not. They are the only people here who sleep properly."),
("Signing out","Everyone is counted at the start and end of the day, so that no one is left behind.","The two numbers should be the same. If the second is lower, we go and look. If it is higher, set another place for lunch, be kind to everyone and call Visitor Services."),
]
QUESTIONS=[
("Can I apply now?","No. Applications are not accepted at this time, and there is no form. Unsolicited applications are returned unopened.","No. Two applications once arrived for posts that had not been created yet. They were filed. Both applicants got the job."),
("Are vacancies ever advertised?","No. One was advertised some years ago by mistake, and the notice was withdrawn the same day.","Once, by mistake, for the position of Director of Survey and Mapping. There was one application. She already had the job, and pointed this out."),
("Do I need experience?","It depends on the position. Many staff joined from other land agencies, although others came from schools, libraries, farms and call centers.","It depends on what you have seen. One of our best inquiries officers had no experience at all, and asked eleven questions."),
("Can I tell my family what I do?","Yes. Staff are free to describe their work, which most people find uneventful.","Yes. Tell them about the drainage. They will stop asking within a week. If one of them does not stop, tell us, because we are always short of people like that."),
("What is the hardest part of the job?","Most staff say that it is the weather.","Going home and being asked how your day was."),
("What if I already work here?",None,"It happens. Check for a pay stub with your name on it, and do not be alarmed if the first one is dated last year."),
]
RAY=("I was picking up litter when I got this job, and I still pick up litter. People think that the work is knowing things. Mostly it is turning up, in the right boots, again.","I was picking up litter, and I found a compass. Everyone here has some version of that. You bend down for one thing, and you come back up holding another.")
# name, how they are described, link on the staff page, public, cleared. Keep each voice as it is on the staff page
STORIES=[
("Denise Fowler","Inquiries officer, joined 2012","caller","I was selling flooring, and I called up to ask about a light. By the end of it I was asking about the job! I still know an awful lot about flooring, if anybody needs it.","They asked why I wanted to work here. I said, honey, you just told me what you told me, and you think I’m going back to flooring?"),
("Gwen Abbott","Supply driver, joined 2005","supplies","Hauled freight for nine years. Freight never once said thank you.","Hauled one crate for them as a contractor. It hummed. I turned my radio down so it could hear itself. Turns out that was the interview."),
("Samuel Reyes","Visitor care officer, joined 2014","visitor-care","I worked nights at a hospital. It’s the same job. Somebody is waiting, and you wait with them.","A woman came in who had been missing since 1990. Everyone had questions for her. I asked if she was cold. There were two people in the corridor, and one of them wrote that down."),
("Milo Tran","Assistant surveyor, joined 2024","quill-flat","My professor put my name in. I didn’t even know that there was something to put it in for! I got the letter and thought I was in trouble.","My professor told them that I once stopped a lecture for forty minutes to ask why a map had a fold in it that the ground didn’t. I thought I was in trouble. I sort of was! It’s great."),
]
# (public time, cleared time), (public, cleared)
SHIFT=[
(("6:45 a.m.","10:45 p.m."),("Arrive early. The night crew has left the stove warm and a note about the gate, which sticks. Coffee comes before paperwork.","Arrive early. The evening crew goes over the day in one sentence. If it takes two, you stay by the door and keep your coat on.")),
(("8:00 a.m.","Midnight"),("Walk the fence, about three miles. Write down loose wire, fallen branches and anything that an animal has dug under.","Walk the fence. You are looking for places where it has been leaned on, and from which side.")),
(("10:30 a.m.","1:30 a.m."),("A family has taken the wrong road. Show them the map, recommend the waterfall and wave until they are out of sight.","Someone is standing at the gate. Ask if they are all right. If they are on your list, unlock it and say, “There you are.” If they are not, ask again.")),
(("12:30 p.m.","3:00 a.m."),("Lunch on the tailgate. The rule is that no one talks about work, and everyone does.","Soup. The rule is that you save the strange part until everyone has finished eating.")),
(("2:00 p.m.","4:15 a.m."),("Fix the gate. It is the same hinge as last time. Explain to the hinge, politely, that this has to stop.","The quiet hour. Nothing has ever happened at this time. Every crew, at every site, has mentioned how hard it is to believe that.")),
(("3:30 p.m.","6:45 a.m."),("Write the log, fill the kettle and leave a note about the hinge for whoever is next.","Write the log, fill the kettle, and count the crew twice. Then drive home behind a school bus and try to have a normal breakfast.")),
]
SUITED=[
("I do not mind rain.","You count the people in a room without deciding to."),
("I can read a map without turning it around.","You have passed a door in a building that you know well and thought: was that there before?"),
("I keep a spare flashlight, and I know where it is.","You were once given a sensible explanation. You said thank you, and you still think about it."),
("I have waited for a late bus without telling anyone about it.","You say good night to rooms."),
("I put things back where I found them.","An animal has looked at something just behind you, and you chose not to turn around."),
("I notice when a clock is wrong.","There is a staircase that you have only seen in dreams, and you would know it anywhere."),
]
SUITED_RESULTS=[
(0,"Nothing checked yet. Take your time, as most of this work is waiting.","Nothing checked yet. That is a good answer, and you should enjoy it."),
(1,"You would do well on a trail day. Lunch is provided.","Once or twice is only a long week. Get some sleep, and leave a light on if you like."),
(3,"You would suit a site crew. Bring a hat.","You would suit a night crew. You would also know, without being told, which chair is taken."),
(5,"You would suit almost any office. There are still no vacancies, and we are sorry about that.","You do not need to do anything. If two people stop by, and one of them starts talking about fences, let them finish."),
]
def page(v):
    P=lambda *a:"".join(f"<p>{v(p,i)}</p>" for p,i in a)
    parts=[
    ("careers","Careers",P(("The Department has 235 employees in seven offices. They include rangers, surveyors, archivists, drivers and clerks, and one person whose whole job is keys. Most of them stay for many years.","The Department has 235 employees, plus one. Few of them planned to work here. Most of them noticed something, and then could not stop noticing."),("Vacancies are filled from within the federal service, and applications are not accepted at this time. If you have ever wondered who fixes the sign at the far end of the trail, though, this page is about them.","You cannot apply. This is not to keep people out. It is because everyone who belongs here has turned up anyway."))),
    ("filled",v("How positions are filled","How we find people"),steps(v,HIRING)),
    ("fields","Fields of work",rows(v,FIELDS)),
    ("stories",v("How they got here","How they got here, honestly"),'<div class="voices">'+"".join(saying(v,p,i,f'<a href="staff.html#{k}">{n}</a><br>{j}') for n,j,k,p,i in STORIES)+"</div>"),
    ("shift",v("A day on a site crew","A night on a site crew"),f'<p>{v("Every site is different, but the days have a good deal in common. This one is typical.","Every site is different, but the nights have a good deal in common. This one was quiet.")}</p><ul class="rows">'+"".join(f"<li><h3>{v(*t)}</h3><p>{v(*x)}</p></li>" for t,x in SHIFT)+"</ul>"),
    ("suited",v("Would the work suit you?","Have you noticed anything?"),f'<p>{v("Check anything that is true of you. This is for fun. It is not an application, and nothing is saved or sent.","Check anything that has happened to you. It is not an application. Nothing is saved or sent, and we would rather that you kept it to yourself.")}</p>'+ticks(SUITED_RESULTS,"".join(tick(v(p,i)) for p,i in SUITED)+RESULT)+"<noscript><p>The boxes need JavaScript.</p></noscript>"),
    ("transfers","Transfers from other agencies",P(("Many members of Field Operations began in other land agencies, often as park rangers. Their knowledge of terrain, wildlife and visitor safety is directly useful, and service with another agency counts toward leave and retirement.","About a third of Field Operations used to be park rangers, including its Director. They tend to ask for a transfer in the week after they find something, and they tend to describe it as a wish for a change of scenery."),("Transfers are arranged between the two agencies. A ranger who joins the Department usually starts on a site crew and may later lead one.","The other agencies have never asked where their rangers go. A few send a card. A ranger who joins us keeps the old habits and the old boots, and usually starts on a site crew. We change only one thing: here, when the birds stop singing, you are allowed to say so."))),
    ("graduates","Recent graduates",P(("The Department takes a small number of trainees each year, on the recommendation of their colleges. The program lasts twelve months and includes four placements.","Trainees are chosen by their teachers, who are asked one thing: which student asks the question that stops the class? The program lasts twelve months. No one has left early, although one finished before starting."))+f'<table><thead><tr><th scope="col">Months</th><th scope="col">{v("Placement and training","Placement, and what is learned")}</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{a}</th><td>{b}. {v(p,i)}</td></tr>' for a,b,p,i in YEAR)+f'</tbody></table><p class="meta tablenote">{v("Note: Trainees who complete the program may be offered a permanent position.","Note: In 2025, a trainee used the question to ask about the stars. The trainee has been given an <a href=" + chr(39) + "staff.html#quill-flat" + chr(39) + ">office</a>.")}</p>'),
    ("veterans","Veterans",P(("Veterans work in every office of the Department, and their experience is valued. Many are used to long shifts, remote postings and careful procedures.","Veterans work in every office. They do not need to be told why a gate has to be watched, and they are the only new staff who bring their own socks."))+rows(v,VETERANS)),
    ("volunteer","Volunteers",P(("Volunteers give their time at open sites across the country. No experience is needed, and groups are arranged through local parks and schools.","Volunteers help at the open sites. They are told nothing, they are thanked properly, and they do a great deal of good."))+rows(v,VOLUNTEER)),
    ("questions","Common questions",rows(v,QUESTIONS)),
    ]
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>Join the Department</h1>
    <p>{v("How positions are filled, what the work is like, and how recent graduates, veterans and volunteers take part.","How people come to work here. Most of them were found. A few found us first.")}</p>
  </div>
</section>
<section class="policypage joinpage">
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>At a glance</h2>
      <dl class="facts">
        <div><dt>Employees</dt><dd>{v("235","235, plus one")}</dd></div>
        <div><dt>Offices</dt><dd>7</dd></div>
        <div><dt>Current vacancies</dt><dd>{v("None","None. One is being held")}</dd></div>
        <div><dt>Applications</dt><dd>{v("Not accepted","Not accepted. Expected anyway")}</dd></div>
        <div><dt>Prepared by</dt><dd><a href="office-director.html">Office of the Director</a></dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{"".join(f'<li><a href="#{i}">{h}</a></li>' for i,h,_ in parts)}</ul>
    </nav>
    <div class="office-main">
      <p class="panel real">This is a fan fiction project. There are no jobs or programs here, and nothing can be applied for. For real federal jobs, visit <a href="https://www.usajobs.gov/">USAJOBS.gov</a>. To volunteer on real public lands, visit <a href="https://www.volunteer.gov/">Volunteer.gov</a>.</p>
      {saying(v,*RAY,"Ray Dufresne, Director of Field Operations",True)}{"".join(f"""
      <h2 id="{i}">{h}</h2>
      {x}""" for i,h,x in parts)}
      <p>{v('Read about <a href="staff.html">the people who work here</a> or the <a href="handbook.html">employee handbook</a>.','Read what <a href="staff.html">the staff</a> said when they were asked to be honest.')}</p>
    </div>
  </div>
</section>'''
