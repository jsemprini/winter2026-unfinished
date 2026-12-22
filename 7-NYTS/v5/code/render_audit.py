from pathlib import Path
import subprocess,re,fitz
text=subprocess.check_output(['pandoc','-f','gfm','-t','html','NYTS_Audit_Log_v5.md'],text=True)
parts=re.split('(?=<h2)',text)
doc=fitz.open()
for i,content in enumerate([''.join(parts[:2])]+parts[2:],1):
    page=doc.new_page(width=612,height=792)
    page.insert_text((46,32),'NYTS    /    AUDIT DECISIONS      V5',fontsize=9,color=(.05,.42,.42))
    page.draw_line((46,748),(566,748),color=(.7,.8,.85))
    page.insert_text((46,767),'RESEARCH METHODS    /    21 DECEMBER 2026',fontsize=8)
    page.insert_text((548,767),str(i),fontsize=9)
    print(page.insert_htmlbox(fitz.Rect(45,48,567,736),content,css="""body{font-family:sans-serif;color:#173345;font-size:11pt}p{line-height:1.33;margin:10pt 0}h1,h2{color:#104858;margin:0 0 12pt}strong,a{color:#00665f}td,th{font-size:10pt;padding:4pt}th{background-color:#d7e9eb}tr:nth-child(even){background-color:#ecf4f4}"""))
doc.subset_fonts()
doc.save('NYTS_Audit_Log_v5.pdf',garbage=4,deflate=True)
