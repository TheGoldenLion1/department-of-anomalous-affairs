"""Buttons in five case files. Each has a public and a cleared side, and nothing is saved or sent. The behavior is in script.js.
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
# Lake Ansel. Public: a check based on real ice safety advice, so keep it correct. Cleared: a hand of cards. Nobody is ever seen
ICE=[
("Less than 4 inches","Stay off the ice. It will not reliably hold a person, even if it looks solid or there are tracks on it."),
("4 inches or more","Four inches of new, clear ice is the least that is recommended for one person on foot. Ice is rarely the same thickness all over, and white or snow-covered ice is weaker. At Lake Ansel, stay on the shore whenever warning signs are in place."),
("I have not measured it","Stay off the ice. You cannot tell how strong ice is by looking at it, by the temperature or by who else is on it."),
("There is already a hut on it","Stay off the ice. A hut does not mean that the ice is safe. Leave the hut alone. Its position has already been reported."),
]
CARDS=dict(
 start="Five cards each, dealt before you arrived. You go first, and then you take turns. The hut plays by holding its card up to the window. The higher card takes the round. The hut takes ties, because it is their table.",
 win=["You take it. One of the crew thinks that the hut let you have that one.","Yours. The curtain moves, very slightly, in a congratulating sort of way.","You take that one. The lamp flickers."],
 lose=["The hut takes it. The card was held up quite gently.","Theirs. There is a small cough from across the ice, as if to apologize.","The hut takes it, and turns its card to face you so that you can see that it was fair."],
 won="You won, {a} rounds to {b}. A plate is put out on the ice with one cookie on it. Dot Lindqvist is 141 games behind and would like to know how you did that.",
 lost="The hut wins, {b} rounds to {a}. The lamp goes off and on once, which means good game. Nobody on the shore has ever felt bad about losing to it.",
 again="Deal me in again")
def ice(v):
    pick="".join(f'<button type="button" class="choice" aria-pressed="false" data-say="{html.escape(t)}">{b}</button>' for b,t in ICE)
    return f"""
    <h2>{v("Check before you step out","Deal me in")}</h2>
    <p>{v("How thick is the ice? Choose an answer to see the advice.","This is how the winter crew spends its evenings. Play from the shore. Do not go out to collect your winnings.")}</p>
    <div class="pub play" data-advice hidden><div class="choices">{pick}</div><div class="answer" aria-live="polite"></div></div>
    <div class="int play" data-cards="{J(CARDS)}"></div>{NOJS}"""
# Tamsen Ridge. The forecast is real and comes from the National Weather Service when the button is pressed. {names} are filled in by script.js
RADIO=dict(
 opening=["Tamsen Ridge. Go ahead.","Tamsen Ridge. Good evening. Go ahead.","Tamsen Ridge. Yes, still here. Go ahead."],
 wet="A hat would be sensible.",cold="You will want the thicker socks.",fine="It should be a pleasant one.",
 again=["Tamsen Ridge. It is the same as it was a moment ago. Tomorrow has not changed.","Tamsen Ridge. I do one day at a time, I’m afraid.","Tamsen Ridge. Other than that, it is very quiet up here. Thank you for asking.","Tamsen Ridge. You should get some rest. I will be here."],
 note=("The forecast is real and comes from the National Weather Service for the area around Forks, Washington.","The forecast is real and comes from the National Weather Service. If it turns out to be wrong, that was them. The voice gives its own report at 6:00 p.m."))
def radio(v):
    import weather
    _,_,lat,lon,_=weather.STATIONS["tamsen-ridge"]
    return f"""
    <h2>{v("Tomorrow’s forecast","Ask for tomorrow’s weather")}</h2>
    <p>{v("Press the button for tomorrow’s forecast near Tamsen Ridge.","The radio is in the cupboard. It is not plugged in. Say who you are, ask nicely and let go of the button.")}</p>
    <div class="play" data-radio="{J(dict(RADIO,lat=lat,lon=lon))}" hidden><button type="button" class="button">{v("Get the forecast","Call Tamsen Ridge")}</button><div class="answer" aria-live="polite"></div><p class="meta" hidden>{v(*RADIO["note"])}</p></div>{NOJS}"""
PLAY={"saint-orrin":party,"lantern-caves":watch,"staff-guidance":explain,"lake-ansel":ice,"tamsen-ridge":radio}
def play(slug,v): return PLAY[slug](v) if slug in PLAY else ""
