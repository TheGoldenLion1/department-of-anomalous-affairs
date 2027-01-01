"""The memorial wall. This page is not a joke. The seven entries are ordinary deaths, and they are word for word the same in both views.
Never add anything strange to them. The blank space is for Edith, and the page does not say so."""
from layout import frame
NAMES=[
("1949","Leonard Voss","Driver","Leonard was bringing supplies to a survey crew in Montana when a flooded road gave way. He had telephoned the night before to say that he would be late and that they should eat without him. They waited. He was twenty-eight, and he was the only one of them who could sing."),
("1957","Grace Whitfield","Radio operator","Grace was a passenger on a mail plane that was lost in bad weather on the Alaska coast. She had spent six years talking other people safely through the same weather, and eleven of them came to the service. Most had never met her and knew her at once from each other’s descriptions of her voice."),
("1966","Arturo Benavides","Crew chief, Field Operations","Arturo had a heart attack while mending a fence on a Tuesday afternoon. He was sixty-one and had been asked several times to take a desk. His crew finished the fence, because he would have mentioned it. It is still standing, and it is straight."),
("1979","Helen Moberg","Archivist","Helen was ill for two years and came to work for most of it. She labeled every drawer in the archive by hand so that the next person would be able to find things. Her labels are still in use, and nobody is allowed to replace them with printed ones."),
("1985","Dale Pruett and Robert Ames","Site crew","Dale and Robert were driving home after a night shift and were hit by a truck on an icy road. They had worked together for nine years and shared a car to save on gas. They argued about the radio the whole way, every day, and each of them had told his wife that the other had terrible taste."),
("1998","Yvonne Castellano","Field surveyor","Yvonne fell while helping an injured hiker down from a ridge in Colorado. The hiker lived, and sends flowers every October. Yvonne’s son has them now. He asked us to keep the card."),
("2011","Samuel Okafor","Night officer","Samuel died in his sleep at home, three weeks before he was due to retire. He had already trained his replacement and left a note with the names of everyone’s children, so that the new officer would know whom to ask after."),
]
PEOPLE=8
DAY=[
("Each spring","A short service is held at headquarters on the Friday before Memorial Day. Families are invited, and travel is paid for. The names are read by a member of staff who has joined within the past year.","A short service is held at headquarters on the Friday before Memorial Day. Families are invited, and travel is paid for. The newest person reads the names, so that there is always someone who will remember them for longer than the rest of us."),
("Each morning","The wall is dusted before the building opens, and the stone is checked once a year for wear. Nothing is placed in front of it.","The wall is dusted before the building opens. No one has ever been assigned to do it. When Owen Marsh asked who did, nine people said that they had thought it was only them."),
]
def page(v):
    assert sum(2 if " and " in n else 1 for _,n,_,_ in NAMES)==PEOPLE
    wall='<ul class="rows wall">'+"".join(f'<li><div><h3>{n}</h3><p class="meta">{j}, {y}</p></div><p>{t}</p></li>' for y,n,j,t in NAMES)+"</ul>"
    day='<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in DAY)+"</ul>"
    body=f'''
      <p>{v("The memorial is a plain stone wall in the entrance hall at headquarters. It carries the names of eight people who died while they were employed by the Department. It was built in 1950, the year after Leonard Voss was killed, because his crew asked for it and offered to do the work themselves. Visitors on official business are welcome to stop and read it.","The memorial is a plain stone wall in the entrance hall at headquarters. Leonard Voss’s crew built it in 1950, on their own time, and it is very slightly crooked. The building has added a great many rooms since 1950 and has moved most of the others. It has never moved this one.")}</p>
      <h2 id="names">The names</h2>
      <p>{v("These entries were written by the people who worked with them. They are listed by year.","These entries are the same in both views. There is nothing to add. None of these deaths had anything to do with what we keep here. It was roads, weather, ice and hearts. Every year someone goes back through the files to look for a better reason, and there isn’t one.")}</p>
      {wall}
      <h2 id="space">The space on the wall</h2>
      <p>{v("There is a space between the third name and the fourth, about the width of one line. It was left for the balance of the design, and there are no plans to fill it.","There is a space between the third name and the fourth, about the width of one line. In June 1974 the stonecutter was sent for, and had unpacked the chisels when Thomas Akana came down the stairs and asked what the job was. The stonecutter was given lunch and sent home.")}</p>
      <p class="int">It has been measured for a name twice since then. Both times, the order was returned in the internal mail, unsigned, with one word written across it in pencil: early.</p>
      <h2 id="cards">{v("The cards","116 cards")}</h2>
      <p>{v("In 2018, half of the people who worked here were lost in a single afternoon, as they were everywhere. Their names were written on cards and taped along the foot of the wall. In 2023, when they came home, the cards were taken down. Visitors sometimes ask about the small marks in the stone. They were left by the tape, and we have decided to keep them.","In 2018, 116 of us were gone between one minute and the next. There was a proposal to carve the names. Director Amory said that the stone was for people who were not coming back, and that she had not been told that yet. So we wrote them on cards and taped them to the wall at the bottom, where they could be reached.")}</p>
      <p class="int">They stayed there for five years. The tape was replaced every spring. In October 2023, each person was asked to come down to the hall and take their own card off the wall. It took most of a day, because nobody wanted to go back upstairs. Walter Bexley still carries one in a jacket pocket. There are 116 small marks in the stone, and Facilities has been asked never to clean them off.</p>
      <h2 id="service">Remembering them</h2>
      {day}
      <p>{v('Read about the people who work here now on the <a href="staff.html">staff page</a>.','Everyone on the <a href="staff.html">staff page</a> has walked past this wall, if only on their first day. Most people touch it. It is worn smooth at about shoulder height.')}</p>'''
    return frame(v,("about.html","About the Department"),"Memorial wall","Memorial wall",("Remembering the members of staff who died while serving the Department.","Eight names, one space and 116 small marks."),"About the memorial",
     [("Location","Headquarters, entrance hall","The entrance hall. Always"),("Put up","1950","1950"),("Names","8","8"),("Service","Friday before Memorial Day","Friday before Memorial Day. Coats are kept on, as the door is left open")],
     [("names","The names"),("space","The space on the wall"),("cards",v("The cards","116 cards")),("service","Remembering them")],body,"memorialpage")
