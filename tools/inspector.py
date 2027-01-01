"""The Inspector General report, 2026: an outside auditor spends three weeks at the Department.
The public copy is an ordinary clean audit. The cleared copy keeps the auditor's own notes.
The public cost table must add up and the cleared one must not. Never add a hotline, a form or contact details."""
FACTS=[("Report number","IG-26-11","IG-26-11"),("Fieldwork","September 8 to 25, 2026","September 8 to 25, 2026. It felt longer, and was checked"),("Issued","November 30, 2026","November 30, 2026"),
("Lead auditor","L. Frost","L. Frost, who was not told"),("Findings","6","6, and one not written down"),("Recommendations","6","6. One was declined in a single word")]
BRIEF=[
("The Office of Inspector General reviewed how the Department of Anomalous Affairs manages its personnel records, property and purchases. Spending was properly supported, stored objects were accounted for, and no evidence of waste was found.",
 "I was sent to find out why a small agency buys so much fence. I expected to find that there was no fence. In nineteen years of auditing, I have never been so thoroughly wrong about a thing and had so much of it shown to me."),
("The review identified six matters that need attention, most of them minor. The Department agreed with five of the six recommendations and has completed four.",
 "Every receipt was in order. Every object was where the list said it was. The only error that I found was in the number of people, and everybody I told about it thanked me and asked whether I had eaten."),
]
WHY=[
("Each agency is reviewed from time to time to confirm that public money is spent as intended. The Department had not been reviewed since 1983. It was selected because its spending on fences is high for an agency of its size.",
 "The Department had not been reviewed since 1983. The file from that year is one page long. It says that everything is in order, and that the reviewer would like to stay. I took this for a joke, and then I was shown the clock they were given when they retired."),
("The review asked three questions: whether the Department knows who it employs, whether it can find what it owns, and whether it pays a fair price for what it buys. The auditor was given a desk, a set of keys and access to all financial records.",
 "I set myself three questions. Does the Department know who works for it? Can it find what it owns? Does it pay a fair price? The answers are no, yes and yes, and I had been so sure that it would be the other way around. I was given a desk. It had my name on it already, spelled correctly, in a frame that was not new."),
]
SCOPE=[
("Personnel","Staff lists, timesheets and payroll records were compared for all 235 employees.","I compared the staff list with the staff. This is normally the easy part."),
("Property","A sample of 60 stored objects was checked against the catalog, along with the register of keys.","I chose sixty objects at random from the catalog. When I arrived, the lights were already on in those sixty rooms."),
("Purchases","All purchases of more than $500 were traced to an invoice, and a sample of smaller ones was reviewed.","All of them had invoices. So did several things that had not been bought yet."),
("Site visits","The auditor visited headquarters, one storage building and three field sites.","I asked to choose the sites myself. I was told that this was fine, and that my room at the first one was ready."),
]
DIARY=[
("September 8","An opening meeting was held with the Director and the directors of the other four offices. The purpose and timing of the review were explained, and a list of the documents needed was handed over. Most of them were supplied the same afternoon.",
 "There were five people and six chairs, so I sat in the sixth. Nobody spoke. Director Amory looked at the chair, then at me, and sent out for a seventh. I was very politely moved."),
("September 10","The staff list was compared with attendance and payroll records at headquarters. Staff at field sites were confirmed by radio, with the help of their supervisors.",
 "I counted the employees and got 236. I thought that I had included myself, and counted again without me. 236. I then included myself, to see what would happen, and got 237. I went for a walk."),
("September 15","The boundary fence at Harrow Basin was inspected by vehicle and compared with invoices for posts, wire and gates. Two sections that were being replaced were seen in progress.",
 "I was asked to leave my badge in the truck. I drove beside the fence for most of the morning, and it is all there. At noon I asked why it faces inward. The crew member said, “So do we,” and offered me half a sandwich."),
("September 17","Night staffing at Lantern Caves was observed for part of a shift, and overtime records were reviewed. Two people are needed at all times for safety.",
 "The Department pays two people, all night, every night, to watch a rope. I had come to question this cost. I sat with them from eleven until two. Nothing happened. I have withdrawn the question, and I would like it noted that two may not be enough."),
("September 21","Supplies, kitchens and meeting rooms at headquarters were inspected. Furniture was counted and compared with purchase records.",
 "I was counting chairs and took a wrong turn. I found a room with a lamp, a clock that was right and twelve more of them, one with a coat over it. It was the most restful room that I have been in all year, and I stayed longer than I should have. In the corridor I met Owen Marsh, who was carrying a plan of the building and wanted to know which way I had come. I pointed. We both looked at the wall for a while."),
("September 22","The sample of 60 objects was inspected in secure storage with the help of the office director. Each object was compared with its photograph and catalog entry.",
 "All sixty were present, and all but one were facing the wall. Harold Pruitt said good morning to it, asked me to do the same and turned it around. In my notes for that room I have written “good morning”, twice. I said it once."),
("September 24","The review of records was completed. In the afternoon, the auditor helped with a staff photograph in the parking lot.",
 "As the only person who did not work there, I was asked to take it. I counted them through the lens before I pressed the button, which is a habit. I have since been sent a print. I counted that as well."),
("September 25","A closing meeting was held, and the draft findings were discussed. The Department corrected two dates and asked for no other changes.",
 "I was asked whether I had any questions. I had one. Director Amory got up and closed the door before she answered it. The answer is not in this report. The careful reader will notice that the question is not, either."),
]
# title, (public text, cleared text), (public recommendation, cleared recommendation)
FINDINGS=[
("Payroll prints one more pay stub than there are employees",
 ("In each month reviewed, 236 pay stubs were printed for 235 employees. No payment was made for the additional stub. The Department explained that it is a test page, used to check the printer.",
  "In each month reviewed, 236 pay stubs were printed for 235 employees. No money is paid for the last one, and yet it is collected. I asked Payroll who collects it. Marian Tate looked at me for some time and said that I seemed a careful person, and that she was sorry."),
 ("Mark the test page clearly, or stop printing it.","Correct the staff list.")),
("Spending on fences is high but supported",
 ("Fencing and signs are the Department’s largest expense. All purchases reviewed matched an invoice, and the fencing was seen in place. The cost is explained by the length of the boundaries and by the weather.",
  "I have audited agencies where “fencing” meant a boat. Here it means fence. The quantity is right, the price is fair and the workmanship is excellent. It is only when you ask what it is for that people begin to talk about drainage."),
 ("Keep fencing invoices for seven years.","Keep the invoices for seven years. Keep the fence for as long as it takes.")),
("Three keys are not matched to a lock",
 ("The Department holds 902 keys and 899 locks. The remaining three keys are kept on a separate hook. They are believed to be spares from before the building was extended.",
  "There are three keys without locks, and three storage rooms with a lock on the inside that nobody installed. I suggested that the two might be connected. The meeting was adjourned for lunch, and after lunch it was about something else."),
 ("Identify the three keys or dispose of them.","Identify the three keys. I no longer recommend trying them.")),
("Labels in secure storage are difficult to read",
 ("All 60 objects in the sample were found in the correct room and in good condition. Labels are small and face away from the door, so staff must enter each room in order to read them.",
  "The labels face away from the door because the objects do. I asked whether it would not be simpler to put the labels on the other side. I was told that this had been tried, and that some of the objects had read them."),
 ("Use larger print, and place a second label on the door.","Put a second label on the door. Write nothing on it that you would not say to the object.")),
("The Department buys more chairs and tea than expected",
 ("Spending on chairs, tea and kettles is about three times the average for an agency of this size. The Department explained that many of its staff work at night, outdoors and in small buildings without other facilities.",
  "I asked why one hut with one observer needs twelve chairs. I asked why a cave needs an account with a tea merchant. In each place I was given a chair and a cup of tea, and I found that my notes for the rest of the afternoon were not very critical."),
 ("Buy these items in larger quantities to reduce the cost.","Buy in larger quantities. Running out would be a mistake.")),
("Drainage work is not fully described",
 ("Drainage is given as the reason for several closures, although no plan of the drains was available during the review. The Department explained that most of the work is below ground. A plan has since been supplied.",
  "I asked to see the drains. Denise Fowler, of Public Information, was kind enough to tell me about them for fifty minutes. At the end I had no further questions. I would like to record that I noticed this happening to me and was unable to prevent it."),
 ("Publish a short description of drainage work.","Withdrawn. I have been told quite enough about the drainage.")),
]
ACTIONS=[
("1","Mark or stop the test page",("Under review","Declined"),("The printer will be replaced in 2027","No. C. Amory")),
("2","Keep fencing invoices",("Completed","Completed"),("In place since October","They were already kept, back to 1947")),
("3","Identify three keys",("Under review","Under review"),("Passed to Facilities and Grounds","Owen Marsh has asked for them, and has asked us not to hurry")),
("4","Label storage rooms",("Completed","Completed"),("New labels were fitted in October","One has been corrected from the inside")),
("5","Buy in larger quantities",("Completed","Completed"),("A yearly order has been placed","Four kettles, and the good tea")),
("6","Describe drainage work",("Completed","Completed"),("A plan was supplied in November","It is 340 pages long. We do not expect questions")),
]
COSTS=[("Chairs",3680,"Cold Ferry has asked for one more"),("Tea, sugar and kettles",4215,"Includes one cup, every May, that no one on staff drinks"),("Pencils",1140,"All delivered to the same desk"),("Printer test pages",15,"Twelve of them, and the clip")]
TOTAL=9050
REPLY=[
("Thank you for the report and for the care that was taken in preparing it. The Department welcomes outside review and is pleased that its spending was found to be in order.","The report is accurate. That is the trouble with it. I have read it twice and removed nothing, and I would like it kept where our own people can find it."),
("We agree with five of the six recommendations. On the first, we believe that the present arrangement causes no harm, and we will consider it again when the printer is replaced.","On the first recommendation, the answer is no. The staff list is correct. It has been correct since 1974, and it is everything else that needs to catch up."),
("The Department will report on the two remaining actions by June 30, 2027.","You asked me one question and did not write it down. I am grateful. You would have made a good surveyor."),
]
AFTER=[("The Office of Inspector General will confirm in the summer of 2027 that the remaining actions are complete. No further review is planned. The Office thanks the Department’s staff for their time, their patience and a great deal of tea.","I have been asked by my own office whether the Department should be investigated. I said no. I said that it should be given whatever it asks for, and a little more for chairs."),
("Any change to the status of the two open recommendations will be shown in the table on this page.",
 "They asked what I had learned. I said that when the count is wrong, you should count again before you decide who made the mistake. My supervisor wrote that down as a training need."),
]
def page(v):
    assert sum(c[1] for c in COSTS)==TOTAL and len(FINDINGS)==len(ACTIONS)==6
    assert sum(a[2][0]=="Completed" for a in ACTIONS)==4
    same=lambda p:p[0] if p[0]==p[1] else v(*p)
    P=lambda L:"".join(f"<p>{v(*x)}</p>" for x in L)
    rows=lambda L:'<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in L)+"</ul>"
    finds='<ol class="steps findings">'+"".join(f"<li><h3>{a}</h3><p>{v(*t)}</p><p><strong>Recommendation:</strong> {v(*r)}</p></li>" for a,t,r in FINDINGS)+"</ol>"
    acts='<table class="actions"><thead><tr><th scope="col">Recommendation</th><th scope="col">Status</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{n}. {a} <span class="rowtext">{v(*d)}</span></th><td>{same(s)}</td></tr>' for n,a,s,d in ACTIONS)+"</tbody></table>"
    costs='<table><thead><tr><th scope="col">Item</th><th scope="col">Cost</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{a} <span class="rowtext int">{i}</span></th><td>${c:,}</td></tr>' for a,c,i in COSTS)+f'</tbody><tfoot><tr><th scope="row">Total</th><td>{v(f"${TOTAL:,}",f"${TOTAL+1:,}")}</td></tr></tfoot></table>'
    parts=[
    ("brief","Results in brief",P(BRIEF)),
    ("why","Why the review was carried out",P(WHY)),
    ("scope","What was reviewed",rows(SCOPE)),
    ("fieldwork",v("Fieldwork","Auditor’s notes"),f'<p>{v("Fieldwork took three weeks and was carried out at headquarters, in storage and at three field sites. These are the main steps.","These notes were left out of the public copy. The auditor asked for them to be kept.")}</p>'+rows(DIARY)),
    ("findings","Findings and recommendations",finds),
    ("actions","Progress on recommendations",f'<p>{v("The table shows the position on December 18, 2026.","The table shows the position on December 18, 2026, when it was last considered safe to ask.")}</p>'+acts),
    ("costs","Costs questioned",f'<p>{v("The auditor asked the Department to explain the following costs for the 2026 fiscal year. All were found to be reasonable, and none has to be repaid.","I questioned four costs. In each case I was given an answer, and in each case I wished that I had not been so sharp about it.")}</p>'+costs+f'<p class="meta tablenote">{v("Note: Amounts are rounded to the nearest dollar.","Note: The total is one dollar too high. Each time that we counted, there was a silver dollar on the table beside the tea. It has been put toward the chairs.")}</p>'),
    ("reply",None,None),
    ("next",v("What happens next","What I told my own office"),P(AFTER)),
    ]
    body=""
    for i,h,x in parts:
        if i=="reply": body+=f'\n      <div class="panel memo message" id="reply"><h2>Response from the Department</h2>{P(REPLY)}<p class="meta">Constance Amory, Director. December 11, 2026</p></div>'
        else: body+=f'\n      <h2 id="{i}">{h}</h2>\n      {x}'
    note='<div class="int"><p>Added December 2026, L. Frost: I have counted the people in my own house since I came home. There are three of us, every time. I had not expected to be disappointed.</p></div>'
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">Inspector General report</li></ol></nav>
    <h1>Inspector General report, 2026</h1>
    <p>{v("An independent review of the Department’s personnel records, property and purchases.","An outsider counted everything. Almost all of it was correct.")}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual igpage">
    <div class="panel glance">
      <h2>About this report</h2>
      <dl class="facts">{"".join(f"<div><dt>{a}</dt><dd>{same((p,i))}</dd></div>" for a,p,i in FACTS)}</dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{"".join(f'<li><a href="#{i}">{h or "Response from the Department"}</a></li>' for i,h,_ in parts)}</ul>
    </nav>
    <div class="office-main">{body}
      {note}
      <p>{v('See also the <a href="annual-report.html">2026 annual report</a>, which shows spending by activity.','See also the <a href="annual-report.html">2026 annual report</a>. The auditor was sent a copy, and returned it with a second chair drawn in the margin.')}</p>
    </div>
  </div>
</section>'''
