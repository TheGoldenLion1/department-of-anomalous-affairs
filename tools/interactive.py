"""Buttons in three case files. Each has a public and a cleared side, and nothing is saved or sent. The behavior is in script.js.
Keep these rare: one on a page at most, and never on the memorial wall."""
import html,json
J=lambda x:html.escape(json.dumps(x,ensure_ascii=False))
NOJS="<noscript><p>This part of the page needs JavaScript.</p></noscript>"
# Saint Orrin. Fifteen people, in a new order each time. The one who is left out of the first count is chosen at random,
# so that no one can work out who is extra. Never change that.
PEOPLE=["A woman with a red umbrella","A man carrying two coats","A boy counting his steps","A woman in a green hat","A man with a camera","A teenager with headphones","An older man with a cane","A girl holding a pinecone","A man reading the sign aloud","A woman with a thermos","A man in a yellow raincoat","A woman with a map","A man looking for his keys","A woman tying her boot","A man who says good evening"]
PARTY=dict(
 pub=dict(people=PEOPLE,rounds=[dict(n=14,done="Fourteen. This matches the ticket log. Thank you for your help.",again="Count another party")]),
 int=dict(people=PEOPLE,rounds=[dict(n=14,done="Fourteen. That is correct. Please count them again.",again="Count them again"),
  dict(n=15,done="Fifteen. They have all been here the whole time, and you would have said that you recognized every one of them. People who try this never agree on who is new. Please do not point.",again="Start from the beginning")]))
def party(v):
    return f'''
    <h2>{v("Count the party","Count them yourself")}</h2>
    <p>{v("Ticket desk staff count each party as it returns. Select each visitor once to see how it is done.","This is how the clerk did it. Select each visitor once as they come back along the path. Take your time. They do not mind.")}</p>
    <div class="pub play" data-party="{J(PARTY["pub"])}"></div><div class="int play" data-party="{J(PARTY["int"])}"></div>{NOJS}'''
# Lantern Caves: (time, entry, what is said below the log)
WATCH=dict(
 pub=dict(button="Record the inspection",again="Start a new log",rows=[
  ("11:00 p.m.","Gate locked. Lights working.","Inspections are recorded every hour."),
  ("Midnight","No change.","The entrance is checked on foot."),
  ("1:00 a.m.","One bat, flying normally.","Bats are not disturbed."),
  ("2:00 a.m.","No change. 56 degrees.","The temperature is the same all year."),
  ("3:00 a.m.","Handrail checked.","One screw was tightened."),
  ("4:00 a.m.","No change.","This is usually the quietest hour."),
  ("5:00 a.m.","Gate locked. Kettle off.","The day crew is on its way."),
  ("6:00 a.m.","Day crew arrived.","Eight entries. The log is complete, and no action is needed.")]),
 int=dict(button="Write down what the line is doing",again="Take another night",pencil=5,rows=[
  ("11:00 p.m.","Tight.","You pass the pen. The chair is more comfortable than it looks."),
  ("Midnight","Tight.","There is water running, a long way down."),
  ("1:00 a.m.","Tight.","It is your turn to read aloud. You do all the voices."),
  ("2:00 a.m.","Tight.","There is a laugh, in the right place. It was not either of you."),
  ("3:00 a.m.","Tight.","You put the kettle on and get down two cups. Then you get down another one."),
  ("4:00 a.m.","Tight.","You reach for the pen. Four o’clock has already been filled in."),
  ("5:00 a.m.","Tight.","The other chair says, “Yes. It does that.”"),
  ("6:00 a.m.","Tight.","The day crew is here. You wrote seven entries, and there are eight. That was a good night. Mind the step.")]))
def watch(v):
    return f'''
    <h2>{v("Keep the inspection log","Take the night watch")}</h2>
    <p>{v("The entrance is inspected every hour. Press the button to record each inspection.","One night, from eleven until six. Every hour, you write one word. It is always the same word, and you have to look before you write it.")}</p>
    <div class="pub play" data-watch="{J(WATCH["pub"])}"></div><div class="int play" data-watch="{J(WATCH["int"])}"></div>{NOJS}'''
# Guidance: what was seen, the official cause, public answer, cleared instruction. Everything leads to the drainage in the end
SIGHTS=[
("A light that followed my car","Reflected light","Headlights can reflect from wet road signs, and the reflection appears to keep pace with the vehicle. The signs are wet because of the drainage.","Ask how long it stayed. If it left when they got home, it was being polite."),
("A door that was not there before","Clerical error","Some older plans leave out maintenance doors. The one that you saw leads to the drains.","Ask whether it was open. If they say “not anymore”, send a crew."),
("A large animal, standing up","Wildlife","Bears sometimes stand to get a better view. This one was probably looking over a culvert, which is part of the drainage.","It was a bear. It is a bear more often than you would think. It is still worth asking what the bear was looking at."),
("Someone who knew my name","Volunteer host","Hosts are friendly and have good memories. Yours may have read your name from the parking log, which we keep because of the drainage.","Ask if they were kind. They usually were. Write down exactly what was said."),
("More people than we arrived with","Ticketing error","Parties are sometimes counted twice at busy times. Lines are longer than usual this year because of work on the drainage.","Ask how many there are now. Ask again at the end of the call. Invite all of them for coffee."),
("An hour that went missing","Differences in elapsed time","Watches can run slow in damp conditions, and conditions are damp where the drainage has not been finished.","Do not ask them what time it is. Ask them for the date."),
("A telephone ringing in a field","Equipment alarm","Underground equipment has an alarm that can sound like a telephone. It lets crews know that there is water in the drainage.","Ask if they answered it. If they did, pass the call to June Whitlock, and do not listen in."),
("A voice, counting","Pump timer","Some pumps announce each cycle so that crews can hear that they are working. They are an important part of the drainage.","Ask if it was counting up or down. Say thank you. Tell them that they are not in any trouble."),
("A smell like a cellar, outdoors","Drainage","This is the drainage.","This one really is the drainage. Enjoy it."),
("Nothing at all, for miles","No cause for concern","That is how the area is meant to be. Thank you for noticing. It means that the drainage is working.","Ask them to say that again, slowly. Then send everyone."),
]
# Answers to further questions. They go around in a circle and never end
DRAINS=[
("A culvert is a pipe or channel that carries water under a road or path. Ours are twelve, eighteen and twenty-four inches wide.","Pause after “twenty-four”. Most people have remembered something in the oven."),
("The width depends on the slope, the soil and the expected rainfall. We use a table to work this out. I can describe the table.","Offer to describe the table. It has never been accepted, but it is a real table, and it is quite good."),
("Each culvert has an inlet, a barrel and an outlet. The barrel is not a barrel. People do ask that.","They do not ask that."),
("Before a culvert is replaced, the old one is inspected, and a form is filled in. There are two kinds of form, and the difference is interesting.","The difference is not interesting. If they ask what it is, hire them."),
("Leaves are the main difficulty. They collect at the inlet in fall. Crews remove them by hand or with a rake, depending on the leaves.","By now you may hear dishes being washed. Lower your voice a little, and go on."),
("Gravel is placed around the pipe to keep it from moving. It is three-quarter-inch gravel. We tried one-inch gravel in 1988.","Do not be drawn on 1988."),
("Water then continues downhill until it reaches another culvert. That one is also inspected. Shall I go on?","No one has reached this point since records began. Go on."),
]
def explain(v):
    buttons="".join(f'<button type="button" class="choice" aria-pressed="false">{s}</button>' for s,*_ in SIGHTS)
    data=dict(sights=[x[1:] for x in SIGHTS],drains=DRAINS)
    return f'''
    <h2>{v("Get an official explanation","Practice giving an explanation")}</h2>
    <p>{v("Choose what you saw or heard, and read the Department’s answer.","Choose what the caller saw. You will be shown what to say, and what to do while you are saying it.")}</p>
    <div class="play" data-explain="{J(data)}" hidden><div class="choices">{buttons}</div><div class="answer" aria-live="polite"></div></div>{NOJS}'''
PLAY={"saint-orrin":party,"lantern-caves":watch,"staff-guidance":explain}
def play(slug,v): return PLAY[slug](v) if slug in PLAY else ""
