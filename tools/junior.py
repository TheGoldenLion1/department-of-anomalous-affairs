"""The Junior Ranger page. The safety advice is real, so keep it correct. Never collect names, ages or anything else from children."""
from layout import frame,saying,ticks,tick,RESULT
FACTS=[("Ages","5 to 12","5 to 12. Older visitors have begun to explain things away"),("Time needed","About two hours","About two hours, by your own watch"),("Cost","Free","Free"),("Started","1976","1976. The sheets were already printed"),("Where","Visitor centers and trailheads","The six sites where the answers are most useful")]
# title, public (for children), cleared (what came back)
ACTIVITIES=[
("Be quiet for one minute","Find a safe place to sit with your grown-up. Close your eyes and listen for one whole minute. How many different sounds can you hear? Wind counts. So does your own tummy. Write them down or draw them.",
 "The average is six. At Hollis Gap the average is seven, and the seventh is always a train. We have asked several times how they spelled the sound. They all spell it the same way."),
("Count the birds","Choose a tree, a pond or a piece of sky. Count every bird that you see in five minutes. Is there one that the others seem to follow? You do not need to know their names. You can make up your own.",
 "Children at Marrow Swamp count the herons more accurately than we do. One added “and the man”. Asked about it, she said that he was not a bird, and that this was why she had put him separately."),
("Draw a map","Draw a map of the place where you are standing. Put yourself in it. Mark the path, the water and the best tree, and add an arrow for the way home. It does not have to be neat. A good map is one that a friend could use.",
 "The maps are collected by Survey and Mapping, which has corrected its own on eleven occasions. Walter Bexley keeps the best ones on the wall. They have been graded, gently, and never by Walter."),
("Learn a knot","Try a figure eight. Cross the end of your rope over the rope to make a loop. Take the end around behind the rope, and then push it down through the loop from the front. Pull both sides. It should look like the number 8. If it looks like spaghetti, shake it out and try again. Every ranger has made spaghetti.",
 "We teach the figure eight. About once a summer, a child at Lantern Caves ties a different one, very neatly, and says that the lady showed them. They are given the badge at once. There is nothing further that we could teach them."),
("Talk to a ranger","Ask a ranger three questions. You could ask what they like best, what surprised them or what they have for lunch. Then let the ranger ask you one.",
 "Personnel must answer truthfully. Children can tell. The most common question is “Are you allowed to say?”, and the correct answer is “No, but that was a very good question.”"),
("Look up","If you are still here when it gets dark, find the brightest star and point to it. Stand on the same spot for five minutes. Has anything moved? It might be the star. It might be you!",
 "This one was added in 2025, at the suggestion of Milo Tran, who would like it known that “it might be you” is not a joke. Two children at Quill Flat worked out the whole matter in an evening. It had taken us forty-eight years."),
("Count your party","Before you leave, count everyone in your group. Is it the same number that you started with? You have just done the most important job that a ranger does.",
 "In 2026, every child who did this at Saint Orrin Overlook got the right answer on the first try. We would like to know how. We have been getting it wrong since 2003."),
]
LOST=[
("Stop and stay where you are","As soon as you think that you are lost, stop. Pick a tree or a rock nearby and stay beside it. People who stay in one place are found sooner."),
("Be easy to see and hear","Put on something bright. Blow a whistle three times, wait, and do it again. If you hear people calling for you, shout back, even if you do not know them. They are looking for you."),
("Stay warm and dry","Put on your jacket before you feel cold. Sit on your bag and not on the ground. Stay away from water and steep places."),
("You are not in trouble","No one will be angry. Everyone will be very glad to see you."),
]
PLEDGE="I promise to stay on the trail, to look closely, to leave things the way I find them, and to tell the truth about what I saw."
SHEETS=[("Lantern Caves",486),("Saint Orrin Overlook",351),("Hollis Gap",214),("Marrow Swamp",152),("Pell Harbor",109),("Quill Flat",47)]
TOTAL=1359
# age and place, public, cleared. Written the way that children talk
SAID=[
("Age 7, Lantern Caves","It is cold and it smells like a basement and I want to live here.","The lady asked me what day it was and I knew it. It was Tuesday. She said thank you that helps a lot."),
("Age 8, Hollis Gap","The ranger said sorry four times and I was not even hurt.","The person in the waiting room helped me spell patient. I did it two ways and they said both kinds were needed."),
("Age 6, Pell Harbor","I counted nine birds but one was a hat.","There were people up in the light and they waved so I waved. My dad waved too but at the wrong place."),
("Age 9, Marrow Swamp","A heron looked at me like I owed it money.","I left my towel for them. Mom said for who. I said whoever’s turn it is."),
("Age 10, Saint Orrin Overlook","My brother says he saw a snake but he says that everywhere.","I counted us and we were five. Then I did it slower and we were still five. The ranger had to sit down."),
("Age 5, Quill Flat","There is SO MUCH ground.","The ground is going for a walk."),
]
DONE=[
(0,"Check off each activity when you have done it. You need four to earn your badge.","Check off each activity when you have done it. Four are needed. One is already checked, somewhere."),
(1,"You have done {n}. Keep going!","You have done {n}. Our count says {m}."),
(4,"You have done {n}, and that is enough for a badge. Well done, Ranger!","You have done {n}. Our count says {m}, so a second badge has been set aside."),
(7,"You have done all {n}! Even the rangers do not always manage that.","You have done all {n}. Our count says {m}. There are only seven activities, and we have stopped looking for the other one."),
]
GROWNUPS=[
("What to bring","Water, a snack, a hat, a pencil and a piece of rope about as long as your child is tall. Paper copies of the activities are available at visitor centers.","Water, a snack and a piece of rope. Pencils are provided. They are usually sharper when they come back."),
("Stay together","Children must be with an adult for every activity. Before you set out, choose a place to meet if you are separated, and give each child a whistle.","The adult may find that the child is setting the pace. This is fine. Carry the water, and try to keep up."),
("No names are needed","We do not ask for a child’s name, age or photograph, and there is nothing to fill in on this website. Activity sheets are anonymous and may be taken home.","Sheets are anonymous. Most children draw themselves, and we have found that we can recognize them years later, when they come to work here."),
("If your child saw something","Young visitors sometimes describe animals, people or lights that adults did not notice. Thank them, and write it down as they said it.","Write it down exactly as they said it. Do not ask whether they are sure. They were sure before you asked."),
]
def page(v):
    assert sum(n for _,n in SHEETS)==TOTAL
    steps='<ol class="steps">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p>{tick("I did this<span class=sr>: "+a+"</span>")}</li>" for a,p,i in ACTIVITIES)+"</ol>"
    lost='<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{p}</p></li>" for a,p in LOST)+"</ul>"
    rows='<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in GROWNUPS)+"</ul>"
    table='<table><thead><tr><th scope="col">Location</th><th scope="col">Sheets</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{a}</th><td>{n}</td></tr>' for a,n in SHEETS)+f'<tr class="int"><th scope="row">Location left blank</th><td>1</td></tr></tbody><tfoot><tr><th scope="row">Total</th><td>{v(f"{TOTAL:,}",f"{TOTAL+1:,}")}</td></tr></tfoot></table>'
    body=f'''
      <p>{v("Do you ask a lot of questions? Do you stop to look at bugs when everyone else wants to keep walking? Good. That is what rangers do all day. They look after special places, they notice things, and they help people get home. You can start right now. Finish at least four of these activities and tell a ranger about them to earn your badge.","The program was designed to keep children busy while their parents read the signs. In its first summer, the children’s sheets described two locations better than our own survey did. They have been collected ever since. This is not a secret from the children. They assume that we read them.")}</p>
      <h2 id="activities">{v("Activities","Activities, and what came back")}</h2>
      {ticks(DONE,steps+RESULT+f'''<div class="earned" hidden><img src="assets/seal.webp" alt="" width="840" height="840" loading="lazy"><div><p class="badge">Junior Ranger</p><p>{v("This badge is yours. Now say the pledge below, out loud, to somebody you trust.","This badge is yours. It is made of wood, and it will be a little warm. They all are.")}</p></div></div>''')}
      <p class="small js" hidden>The check marks are only on this page. They are not saved, and they disappear when you leave.</p>
      <h2 id="said">{v("What Junior Rangers told us","What they wrote on the back")}</h2>
      <p>{v("There is a space at the bottom of each sheet for anything else. These are some of our favorites from 2026.","The space at the bottom is for anything else. These were copied exactly. The public page uses the other ones.")}</p>
      <div class="voices">{"".join(saying(v,p,i,w) for w,p,i in SAID)}</div>
      <h2 id="lost">If you get lost</h2>
      <p>{v("Practice these with your grown-up before you go for a walk.","This section is the same in both views. It is correct, and it does not need anything added. A six-year-old did all of it in August 1996, in the right order, and was not frightened. She has asked us to keep the last line exactly as it is.")}</p>
      {lost}
      <h2 id="pledge">The Junior Ranger pledge</h2>
      <blockquote class="pledge"><p>{PLEDGE}</p></blockquote>
      <p>{v("Raise your right hand and say it out loud to a ranger. Then you will be given your badge, which is made of wood and has a bison on it. You can wear it on your coat, and you are a Junior Ranger for the rest of your life. It does not run out.","It was written by a nine-year-old in 1977 and has not been improved since. Adults are not asked to take it. The last part would put most of us out of work.")}</p>
      <h2 id="sheets">Activity sheets in 2026</h2>
      {table}
      <p class="meta tablenote">{v("Note: Sheets are counted when they are handed in at a visitor center or trailhead.","Note: The last sheet was in the box at Lantern Caves in the morning. Every answer was right. Under “How old are you?” it says: it depends what year it is. A badge has been left at the gate.")}</p>
      <h2 id="grownups">For parents and teachers</h2>
      {rows}
      <p class="int">Added December 2026, R. Calloway: I have my badge in my desk drawer, and I still think about that last line of the pledge. I told the truth about what I saw. It was seventeen years before I met anyone who wrote it down. Please write it down.</p>
      <p>Before you set out, check the <a href="conditions.html">current conditions</a> and find your park on the <a href="map.html">visitor map</a>.</p>'''
    return frame(v,("map.html","Map"),"Junior Rangers","Junior Rangers",("Activities for young visitors, a pledge and a wooden badge.","Children notice things. This is how we find out what."),"About the program",FACTS,
     [("activities",v("Activities","Activities, and what came back")),("said",v("What Junior Rangers told us","What they wrote on the back")),("lost","If you get lost"),("pledge","The pledge"),("sheets","Activity sheets in 2026"),("grownups","For parents and teachers")],body,"juniorpage")
