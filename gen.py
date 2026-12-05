#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
JADE=(7,64,54); JADE2=(12,96,78); IVORY=(250,246,232); CREAM=(255,252,240); INK=(18,28,26); GOLD=(198,150,44); RED=(176,42,36); PALE=(222,238,228); SAND=(244,230,196); DEEP=(5,34,30); TEAL=(14,78,66); TEAL2=(9,54,48); ROWALT=(8,44,40); MINT=(190,225,205)
def F(sz,bold=False):
    names=["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf","LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"]
    for n in names:
        for d in ["/usr/share/fonts/truetype/dejavu/","/usr/share/fonts/truetype/liberation/"]:
            p=d+n
            if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
img=Image.new("RGB",(W,H),DEEP); d=ImageDraw.Draw(img)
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
# masthead ivory terang vertikal KIRI (balik makro: ground gelap, masthead terang)
d.rectangle([0,0,88,990],fill=IVORY)
d.rectangle([88,0,96,990],fill=GOLD)
strip=Image.new("RGB",(982,88),IVORY); sd=ImageDraw.Draw(strip)
sd.text((16,6),"FRIDAY 4 DECEMBER 2026",font=F(36,True),fill=JADE)
sd.text((18,50),"41 STORIES  •  13 LEADS + ALSO 14-41  •  CLAIMS LABELLED",font=F(16,True),fill=RED)
img.paste(strip.rotate(270,expand=True),(0,4)); d=ImageDraw.Draw(img)
# ALSO kolom kiri-tengah TERANG (kiri terang vs leads kanan gelap)
d.rectangle([104,8,420,42],fill=JADE)
text(114,15,"ALSO TODAY  14-41",F(19,True),SAND,290,22,1)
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
y=46
for i,t in enumerate(also,14):
    d.rectangle([104,y-1,420,y+31],fill=IVORY if i%2==0 else SAND)
    d.ellipse([108,y+2,130,y+24],fill=JADE); d.text((119,y+13),str(i),font=F(11,True),fill=CREAM,anchor="mm")
    text(136,y,t,F(10.2),INK,278,12.5,2); y+=33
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
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=fill,outline=GOLD,width=2)
    d.ellipse([x+7,y+7,x+35,y+35],fill=IVORY if n==5 else GOLD); d.text((x+21,y+21),str(n),font=F(15,True),fill=INK,anchor="mm")
    text(x+42,y+5,head,F(hs,True),SAND,w-50,hs+1.5,2)
    text(x+10,y+40,deck,F(ds),CREAM,w-20,ds+2,4)
# hero merah kanan-atas (was kiri-atas pasir terang)
card(428,8,588,100,1,*main[0],RED,21,13)
card(428,114,290,100,2,*main[1],TEAL,16,11.5); card(726,114,290,100,3,*main[2],TEAL2,16,11.5)
pos=[(428,220),(726,220),(428,300),(726,300),(428,380),(726,380),(428,460),(726,460),(428,540),(726,540)]
for k,(x,y) in enumerate(pos,4): card(x,y,290,76,k,*main[k-1],TEAL if k%2 else TEAL2,14,10.5)
# strip angka ivory di bawah leads kanan
d.rectangle([428,624,1016,658],fill=IVORY); d.line([428,624,1016,624],fill=GOLD,width=3); d.line([428,658,1016,658],fill=GOLD,width=3)
text(438,633,"64 Papua • -6,000 jobs • 6.00% RBI • ~$51,100 BTC • 23y Yoon • 8,700t sub",F(13,True),JADE,570,16,1)
# peta kuadran kanan-bawah: kotak ivory, daratan jade gelap (balik luminansi peta)
d.rectangle([428,666,1016,838],fill=IVORY,outline=GOLD,width=2)
text(438,670,"WORLD MAP — PINS = LEADS 1-13",F(14,True),JADE,400,16,1)
# simplified continents, hand-placed in map box
lands=[[(30,748),(70,740),(120,744),(150,758),(138,776),(118,784),(104,800),(88,792),(70,778),(48,772),(34,762)],
[(100,802),(140,800),(154,816),(138,844),(122,878),(112,886),(106,850),(96,822)],
[(240,786),(274,776),(308,780),(322,796),(306,812),(298,840),(282,866),(264,842),(250,814),(238,798)],
[(248,752),(286,740),(360,736),(452,738),(530,748),(552,764),(520,778),(486,776),(468,790),(444,802),(422,788),(396,796),(370,784),(340,788),(316,778),(290,780),(266,766)],
[(470,832),(520,826),(552,842),(542,866),(500,868),(472,854)]]
def mx(x): return x+420
def my(y): return 690+(y-736)*0.92
for poly in lands: d.polygon([(mx(x),my(y)) for x,y in poly],fill=JADE,outline=GOLD)
pins=[(562,818),(372,752),(352,758),(322,780),(356,790),(282,754),(96,772),(404,800),(128,770),(58,770),(492,778),(506,770),(336,796)]
for i,(x,y) in enumerate(pins,1):
    px,py=mx(x),my(y)
    d.ellipse([px-10,py-10,px+10,py+10],fill=GOLD if i==5 else RED,outline=IVORY,width=2); d.text((px,py),str(i),font=F(11,True),fill=INK if i==5 else CREAM,anchor="mm")
# DATE CHECK pasir terang kanan-bawah (was jade gelap kiri-bawah)
d.rectangle([428,846,1016,984],fill=SAND)
text(438,852,"DATE CHECK — QUARANTINED, NOT FRIDAY NEWS",F(16,True),RED,572,19,1)
text(438,878,"Dec 3 only: Gonzalez return to Venezuela; Carney Canada 2030 emissions; Kyiv mall attack (4 dead); Nepal 3,915 missing declared dead; WMO El Nino; Kim Jong Un home from China; Jensen Huang Senate; ONE-tanker Hormuz claim; Houthi debris injures 4; Gaza 22,500 tents announced; UBS billionaires; Europa Clipper flyby. Dec 2: Thaksin release; S Korea budget. Do not redate.",F(12),INK,572,15,6)
# ticker emas terang BAWAH (was merah atas)
d.rectangle([0,990,1024,1024],fill=GOLD)
text(10,998,"TICKER  HORMUZ CLAIM UNVERIFIED  •  US PAYROLLS -6,000  •  RBI 6.00%  •  BTC ~$51,100 SNAPSHOT  •  PAPUA TOLL 64",F(14,True),INK,1010,17,1)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"))
print("saved entry.png",img.size)
