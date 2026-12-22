"""Render the two-page executive brief from checked tables and narrative."""
import fitz,pandas as pd
def read(k):return pd.read_csv('results/'+k+'.csv').query('year==2025 and group=="all"').set_index('product')
direct=read('self')
paired=read('paired')
doc=fitz.open()
navy='#10374b';teal='#006c72';orange='#af471c';gray='#405e6b'
def rgb(c):return tuple(int(c[i:i+2],16)/255 for i in [1,3,5])
def box(x,y,w,h,color):
    page.draw_rect(fitz.Rect(x,y,x+w,y+h),color=None,fill=rgb(color))
def label(x,y,txt,size=10,color=navy,bold=False):
    face='hebo' if bold else 'helv'
    assert x+fitz.get_text_length(txt,fontname=face,fontsize=size)<581,txt
    page.insert_text((x,y),txt,fontname=face,fontsize=size,color=rgb(color))
def para(y,end,txt,size=11.3,color=navy,x=45,width=522):
    left,scale=page.insert_htmlbox(fitz.Rect(x,y,x+width,end),txt,css=f'*{{font-family:sans-serif;font-size:{size}pt;color:{color};line-height:1.34}}',scale_low=1)
    assert left>=0,txt
def new(i):
    global page
    page=doc.new_page(width=612,height=792)
    box(0,0,612,7,teal)
    label(45,37,'NATIONAL YOUTH TOBACCO SURVEY     /     EXECUTIVE SUMMARY',9,teal,True)
    label(493,37,'2015 - 2025',10,teal,True)
    box(45,742,521,1,'#bed1d5')
    label(45,760,'U.S. GRADES 6-12     /     INDEPENDENT ANALYSIS     /     VERSION 5     /     21 DEC 2026',8,gray)
    label(536,760,f'{i} / 2',9,teal,True)
new(1)
label(45,85,'How common is youth vaping?',27,navy,True)
para(102,168,'In 2025, students estimated that <b>four in ten</b> classmates in their grade vaped. About <b>one in twenty</b> students reported vaping in the past month. The questions measure different things, and the choice matters for public health reporting.',13)
box(45,187,522,146,'#eff6f6')
label(60,209,'2025   /   STUDENTS ANSWERING BOTH QUESTIONS',9,gray,True)
for i,(pr,name) in enumerate([('vape','Vaping'),('smoke','Smoking')]):
    y=233+52*i
    row=paired.loc[pr]
    label(60,y+10,name,11,navy,True)
    for j,(k,color) in enumerate([('peer',orange),('current',teal)]):
        end=140+row[k]*8.4
        box(140,y-5+17*j,end-140,11,color)
        label(end+6,y+4+17*j,f'{row[k]:.2f}%',10,color,True)
box(47,346,10,10,orange);label(63,355,'Average estimate of classmates’ use'.replace('’',"'"),10,gray)
box(310,346,10,10,teal);label(326,355,'Own use in the past 30 days',10,gray)
para(370,425,'Among 21,799 students answering both vaping questions, the difference was <b>35.23 percentage points</b> (95% CI 33.27–37.19). For cigarettes, the difference among 22,015 respondents was <b>26.31 points</b> (24.54–28.07).',11)
label(45,451,'Which number should health departments use?',17,navy,True)
para(464,531,f'For past-month prevalence, keep every valid direct response, including those from students with no peer estimate. That gives <b>{direct.loc["vape","current"]:.2f}% for vaping</b> (95% CI 4.60–5.80) and <b>{direct.loc["smoke","current"]:.2f}% for smoking</b> (1.19–1.60). Leaving out students without peer answers lowers both estimates.')
para(537,613,'For prevention planning, the peer question shows how common students think use is. It asks about classmates in the same grade at school, without specifying a time period. Even students who used neither product estimated that 38.5% of their classmates vaped.')
box(45,627,522,92,'#e8f3f3')
box(45,627,4,92,teal)
para(638,712,'<b>How confident can we be?</b> Direct reports were closer to Monitoring the Future in all ten comparisons across two products and five years. Both surveys rely on self-report. Neither can establish true use or verify a student’s estimate for a particular school.',11,navy,59,493)
new(2)
label(45,81,'What the peer estimates reveal',25,navy,True)
para(95,152,'Students who thought more classmates vaped were more likely to vape themselves. In 2025, current vaping rose at every step from <b>0.84%</b> among students answering zero to <b>10.91%</b> among those answering ten.',12)
page.insert_image(fitz.Rect(45,160,567,364),filename='figures/gradient.png')
para(368,408,'Each point represents a separate group of students in 2025. Bars show 95% confidence intervals. The smoking estimates fluctuate across the response categories.',9.6,gray)
para(412,478,'The endpoint difference for vaping was 10.06 percentage points. After accounting for grade it remained <b>9.12 points</b> (95% CI 7.61–10.62). Shared environments, friend selection or greater awareness among users could contribute. The survey cannot distinguish those explanations.',11)
label(45,502,'What changed from 2022 to 2025?',16,navy,True)
para(513,588,'Among students answering both questions, current vaping declined by an estimated <b>21.5% per year</b>, while perceived vaping declined by <b>2.9% per year</b>. The absolute gap changed by only 1.08 points (95% CI −1.52 to 3.68). Four annual surveys cannot establish that perceptions lag behavior. Smoking trends were less certain.',11)
label(45,610,'Why keep students with missing peer answers?',15,navy,True)
para(621,687,'Among students with valid vaping status, 15.51% of those missing a peer estimate reported vaping, compared with 4.49% of those who answered. In 64.1% of missing records the question was coded as not displayed. Treating all missing answers as refusals would misdescribe the data.',10.8)
para(692,737,'Source: 234,260 records across 11 national survey waves. Eight waves contained vaping perception questions and seven contained smoking perception questions. See the full report for survey methods and limitations.'.replace('Source: ','Based on '),9.2,gray)
doc.subset_fonts()
doc.save('NYTS_Executive_Summary_v5.pdf',garbage=4,deflate=True)
