from pathlib import Path
import subprocess
html=subprocess.check_output(['pandoc','-f','gfm','-t','html','Analysis.md'],text=True)
style="""@page {size:letter;margin:.66in .72in .65in}body{margin:0;color:#172d3c;font-size:11pt;font-family:sans-serif}p{margin:9pt 0}h1,h2,h3{line-height:1.14;letter-spacing:-.35px}h1{font-size:25pt;margin:0 0 10pt}h2{break-before:page;font-size:20pt;color:#0b4557;margin:0 0 15pt}h2:nth-of-type(1),h2:nth-of-type(2){break-before:auto;font-size:16pt;margin-top:17pt;margin-bottom:9pt}h3{font-size:13pt;color:#006663;margin:15pt 0 6pt}a{color:#006663;text-decoration:none}table{border-collapse:collapse;width:100%;font-size:10pt;font-variant-numeric:tabular-nums}td,th{padding:4pt 5pt}th{background-color:#d7e9eb;color:#0b4557}tr:nth-child(even){background-color:#ebf4f3}img{width:100%}strong{color:#0b4557}"""
import fitz,re
doc=fitz.open()
style=style.split('body',1)[1].split('h2:nth')[0]+'h3'+style.split('h3',2)[2]
style='body'+style+' p{line-height:1.32}td,th{padding:3pt 4pt} table{border-spacing:0} a{color:#007576}'
html=html.replace('.svg','.png').replace('<table>', '<table width="100%">').replace('<img ','<img width="491" ')
parts=re.split('(?=<h2)',html)
for i,section in enumerate([''.join(parts[:3])]+parts[3:],1):
 page=doc.new_page(width=612,height=792)
 page.insert_text((49,33),'YOUTH TOBACCO    /    RESEARCH REPORT   V5      •      21 DECEMBER 2026',fontsize=8,color=(.02,.39,.4))
 page.draw_line((49,748),(562,748),color=(.7,.8,.85))
 page.insert_text((49,765),'NATIONAL YOUTH TOBACCO SURVEY    /    2015–2025',fontsize=8,color=(.15,.32,.4))
 page.insert_text((548,765),str(i),fontsize=9)
 print(i,page.insert_htmlbox(fitz.Rect(48,49,564,739),section,css=style,archive=fitz.Archive('.')))
doc.subset_fonts()
doc.save('NYTS_Analysis_v5.pdf',deflate=True,garbage=4)
