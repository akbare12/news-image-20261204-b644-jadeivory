#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
JADE=(7,64,54); JADE2=(12,96,78); IVORY=(250,246,232); CREAM=(255,252,240); INK=(18,28,26); GOLD=(198,150,44); RED=(176,42,36); PALE=(222,238,228); SAND=(244,230,196)
def F(sz,bold=False):
    names=["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf","LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"]
    for n in names:
        for d in ["/usr/share/fonts/truetype/dejavu/","/usr/share/fonts/truetype/liberation/"]:
            p=d+n
            if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
img=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(img)
def wrap(t,font,width):
    words=t.split(); lines=[]; cur=""
    for w in words:
        s=(cur+" "+w).strip()
        if d.textlength(s,font=font)<=width: cur=s
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,width=9999,lh=None,maxlines=99):
    lh=lh or int(font.size*1.18)
    for i,ln in enumerate(wrap(t,font,width)[:maxlines]): d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(wrap(t,font,width)),maxlines)*lh
# ticker atas
d.rectangle([0,0,1024,32],fill=RED)
text(10,8,"TICKER  HORMUZ CLAIM UNVERIFIED  •  US PAYROLLS -6,000  •  RBI 6.00%  •  BTC ~$51,100 SNAPSHOT  •  PAPUA TOLL 64",F(14,True),CREAM,1010,17,1)
# masthead jade gelap kanan vertikal
d.rectangle([928,32,1024,1024],fill=JADE)
d.rectangle([920,32,928,1024],fill=GOLD)
strip=Image.new("RGB",(992,96),JADE); sd=ImageDraw.Draw(strip)
sd.text((16,8),"FRIDAY 4 DECEMBER 2026",font=F(38,True),fill=IVORY)
sd.text((18,54),"41 STORIES  •  13 LEADS + ALSO 14-41  •  CLAIMS LABELLED",font=F(17,True),fill=(190,225,205))
img.paste(strip.rotate(90,expand=True),(928,32)); d=ImageDraw.Draw(img)
# ALSO kolom kanan terang
d.rectangle([604,32,920,1024],fill=CREAM)
d.rectangle([604,32,920,66],fill=SAND)
text(614,40,"ALSO TODAY  14-41",F(19,True),JADE,290,22,1)
also=[
"OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28, published Fri — OECD · Reuters",
"EU duties Fri: China tyres 23.89-24.01%, light thermal paper 28.8-70.5%, 5 years — Reuters · MLex",
"Mercosur leaders meet in Montevideo Fri amid Milei-Lula tension, trade debate — Reuters · CNA",
"Abby Choi ex-husband + 2 ex-in-laws guilty Fri in Hong Kong, life sentences — AP · BBC",
"Ethiopia Fri: amended constitution effective Dec 8; passed Thu — Abay/Fana · EBC",
"France/UK lead Paris talks Fri, ~40 nations, on Russia shadow-fleet sanctions — Reuters · Le Monde",
"Estonia FM Fri: would close Baltic to Russia if it attacks an EU/NATO state — RND/Spiegel · DW",
"Kyiv Fri day of mourning; sometimes 700 MW of 1,600 MW needed — Reuters · SRN",
"4 Syrian officers' bodies home Fri; died Thu in Saudi, officially accident — SANA · MEE",
"Trump Fri: Putin not expected at Florida G20 Dec 14-15; Russia sends senior official — AP · NY Post",
"Bolton sentencing Fri 09:30 EST; sought 5y + $2.25m; outcome unknown — Reuters · AP",
"Japan weighs defence ~¥70tn/$439bn over 5y vs ¥43tn plan; undecided — Reuters",
"France Fri to back EU authorisation of Tesla assisted driving; vote Dec 15 — Reuters · CryptoBriefing",
"Six EU public banks plan €500m+ defence funds, possible 2027 — Reuters · Euronext",
"Tesla assisted-driving upgrade starts some China models Fri; live 2-6 wks — Reuters",
"Kioxia files draft US listing and buyback up to 25% of shares, ¥2.2tn, Fri — Reuters · Morningstar",
"AirAsia Fri: mandatory carbon surcharge RM2-RM15 on intl flights from Jan 15 — Reuters · AFP",
"Sensex Fri +429.57/+0.52% to 83,796.94; Nifty +50.40 to 25,698.90 — HBL · TradeBrains",
"Europe opens lower Fri; STOXX 600 -0.25% to 654.91 after 6 gains — Reuters · Sharecast",
"Brent ~$93, gold ~$3,735/oz Fri snapshot, US-Iran tension — Moneycontrol · HBL",
"Verstappen fastest Abu Dhabi FP1 Fri, 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i",
"Real Madrid Fri extends captain Fede Valverde contract to 30 June 2031 — Real Madrid · Reuters",
"Andhra 204/5 beat Punjab 203/8 by 5 wkts, first SMAT final Fri — IANS · UniqueScores",
"KL Rahul replaces Iyer as India ODI vice-captain Fri — Reuters · ESPNcricinfo",
"Capt Amarinder Singh quits BJP, returns to Congress Fri after 5 years — Hindu BusinessLine · Devdiscourse",
"Esther Muthoni back in Kenya Fri with baby; lashes sentence overturned — People Daily",
"M5.3 quake 12:47 UTC Fri, 113 km NW Lata, Solomons, 10 km deep — USGS · Earth Alerts",
"Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162 Fri; final Sun — Hollywoodbets"]
y=70
for i,t in enumerate(also,14):
    if i%2==0: d.rectangle([608,y-1,916,y+32],fill=(243,238,220))
    d.ellipse([612,y+2,634,y+24],fill=JADE2); d.text((623,y+13),str(i),font=F(11,True),fill=CREAM,anchor="mm")
    text(640,y,t,F(10.2),INK,274,12.5,2); y+=34
# 13 utama kiri-atas
main=[
("PAPUA TOLL: 64 IN SERIES","Police Fri: 62 dead in Papua + 2 in Kendari; 69 hurt, 11,111 displaced; Wamena 39 dead. Riots mainly Dec 1-2, not all Fri. Reuters · AP — OFFICIAL"),
("SAROV BLAST KILLS 5","Thu night Dec 3, disclosed Fri. Powder charge exploded in conventional ammo unit; radiation normal, no public threat. Reuters · AP — OFFICIAL"),
("UKRAINE HITS EXPLOSIVES PLANT","Kyiv: Sverdlov plant, Dzerzhinsk hit overnight into Fri; 53rd GRAU Arsenal targeted; 2 industrial sites damaged. Reuters · Ukraine GS — REPORTED"),
("GAZA CAMPS 'DISASTER ZONES'","Committee Fri urges higher ground. 22,500 tents flooded/damaged (announced Thu); child drowned Wed. Anadolu · ANTARA — REPORTED"),
("HORMUZ: 3 TANKERS 'MINED'","IRGC CLAIM Fri: 3 tankers mined, burned overnight — 2 N of Khasab, 1 near Musandam. Unverified. AP · Arab News — CLAIM"),
("UK/FRANCE-RUSSIA ROW","Ambassador Casey Fri calls Burnham-Macron transcript fake; Paris summons Russian official. Call alleged Oct 16. Reuters · AP"),
("US PAYROLLS -6,000","Nov -6,000 vs +90,000 expected; jobless 4.1% to 4.0%, workforce shrank. Oct +144,000. Reuters · BLS — OFFICIAL"),
("RBI HIKES TO 6.00%","India +50 bp Fri, MPC 5-1; Oct CPI 6.09% above 6% cap; 'calibrated tightening'. RBI · Reuters — OFFICIAL"),
("BITCOIN TESTS $50K","Fri snapshot ~$51,100, lowest since Aug 2024; US BTC ETFs -$715.6m Thu. Not a close. CoinDesk · Reuters"),
("OPENAI REVENUE FLAT ~$50BN","WSJ Fri: ~$50bn annualised to end-Nov, flat 2 months, ~20% under Q4 target; Nvidia -4%. WSJ · Investopedia"),
("YOON SENTENCE CUT 30 TO 23Y","Seoul appeals Fri, drone plot / 2024 martial-law pretext; Kim 23y, Yeo 10y. Reuters · Yonhap — CONFIRMED"),
("N KOREA NUCLEAR SUB","Intel Fri: 8,700t nuclear sub exterior in final build; reactor/launch unclear. Reuters · Yonhap — REPORTED"),
("SAUDI DOWNS HOUTHI MISSILE","Cruise missile to Riyadh region intercepted Fri, 2nd night. Debris injuring 4 was Thu. Al Jazeera · SPA")]
def card(x,y,w,h,n,head,deck,fill,hs=16,ds=11.5):
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=fill,outline=JADE2,width=2)
    d.ellipse([x+7,y+7,x+35,y+35],fill=RED if n==5 else JADE); d.text((x+21,y+21),str(n),font=F(15,True),fill=CREAM,anchor="mm")
    text(x+42,y+5,head,F(hs,True),JADE,w-50,hs+1.5,2)
    text(x+10,y+40,deck,F(ds),INK,w-20,ds+2,4)
card(8,40,588,104,1,*main[0],SAND,21,13)
card(8,150,290,104,2,*main[1],PALE,16,11.5); card(306,150,290,104,3,*main[2],CREAM,16,11.5)
pos=[(8,260),(306,260),(8,342),(306,342),(8,424),(306,424),(8,506),(306,506),(8,588),(306,588)]
for k,(x,y) in enumerate(pos,4): card(x,y,290,78,k,*main[k-1],PALE if k%2 else CREAM,14,10.5)
# strip angka ivory tengah
d.rectangle([0,670,604,706],fill=IVORY); d.line([0,670,604,670],fill=GOLD,width=3); d.line([0,706,604,706],fill=GOLD,width=3)
text(10,680,"64 Papua • -6,000 jobs • 6.00% RBI • ~$51,100 BTC • 23y Yoon • 8,700t sub",F(13,True),JADE,590,16,1)
# peta ivory terang tengah-bawah
d.rectangle([8,714,596,892],fill=(255,254,246),outline=JADE2,width=2)
text(16,718,"WORLD MAP — PINS = LEADS 1-13",F(14,True),JADE,400,16,1)
# simplified continents, hand-placed in map box
lands=[[(30,748),(70,740),(120,744),(150,758),(138,776),(118,784),(104,800),(88,792),(70,778),(48,772),(34,762)],
[(100,802),(140,800),(154,816),(138,844),(122,878),(112,886),(106,850),(96,822)],
[(240,786),(274,776),(308,780),(322,796),(306,812),(298,840),(282,866),(264,842),(250,814),(238,798)],
[(248,752),(286,740),(360,736),(452,738),(530,748),(552,764),(520,778),(486,776),(468,790),(444,802),(422,788),(396,796),(370,784),(340,788),(316,778),(290,780),(266,766)],
[(470,832),(520,826),(552,842),(542,866),(500,868),(472,854)]]
for poly in lands: d.polygon(poly,fill=(165,205,180),outline=JADE2)
pins=[(562,818),(372,752),(352,758),(322,780),(356,790),(282,754),(96,772),(404,800),(128,770),(58,770),(492,778),(506,770),(336,796)]
for i,(x,y) in enumerate(pins,1):
    d.ellipse([x-10,y-10,x+10,y+10],fill=RED if i==5 else JADE,outline=CREAM,width=2); d.text((x,y),str(i),font=F(11,True),fill=CREAM,anchor="mm")
# DATE CHECK jade kiri-bawah
d.rectangle([0,898,604,1024],fill=JADE)
text(12,904,"DATE CHECK — QUARANTINED, NOT FRIDAY NEWS",F(16,True),SAND,580,19,1)
text(12,928,"Dec 3 only: Gonzalez return to Venezuela; Carney Canada 2030 emissions; Kyiv mall attack (4 dead); Nepal 3,915 missing declared dead; WMO El Nino; Kim Jong Un home from China; Jensen Huang Senate; ONE-tanker Hormuz claim; Houthi debris injures 4; Gaza 22,500 tents announced; UBS billionaires; Europa Clipper flyby. Dec 2: Thaksin release; S Korea budget. Do not redate.",F(12),CREAM,580,15,6)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"))
print("saved entry.png",img.size)
