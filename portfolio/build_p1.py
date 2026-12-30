from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from portfolio_tracks import tracks
from portfolio_meta import cats, examples, ways
out="/workspace/chats/9cda5ecdc06952073f121997/portfolio.pdf"
doc=SimpleDocTemplate(out,pagesize=A4,leftMargin=0.7*inch,rightMargin=0.7*inch,topMargin=0.6*inch,bottomMargin=0.6*inch)
st=getSampleStyleSheet()
title=ParagraphStyle("t",parent=st["Title"],fontSize=22,spaceAfter=6)
h1=ParagraphStyle("h1",parent=st["Heading1"],fontSize=15,spaceBefore=8,spaceAfter=4)
h2=ParagraphStyle("h2",parent=st["Heading2"],fontSize=12,spaceBefore=6,spaceAfter=3)
body=ParagraphStyle("b",parent=st["BodyText"],fontSize=10,leading=13,spaceAfter=4)
small=ParagraphStyle("s",parent=st["BodyText"],fontSize=8.5,leading=10.5,spaceAfter=2)
link=ParagraphStyle("l",parent=small,textColor=colors.HexColor("#1af"))
story=[]
story.append(Paragraph("Ashwin Sriramoju",title))
story.append(Paragraph("AI-first forward-deployed engineer, chief-level creative and GTM engineering",h2))
story.append(Spacer(1,0.3*inch))
story.append(Paragraph("Finished, tested work you can deploy or adapt for your operation in Kuwait, Bahrain, Monaco or the EU.",body))
story.append(Spacer(1,0.2*inch))
story.append(Paragraph("Portfolio dated 2026-12-30. For buyers and hiring leads.",small))
story.append(Paragraph("Proof and repos: github.com/ashwinsriramoju296",small))
story.append(PageBreak())
def tbl(rows):
    data=[["Track","Delivers","Proof"]]
    for t,d,u in rows:
        data.append([t,d,Paragraph(f'<link href="{u}" color="blue">{u}</link>',link)])
    t=Table(data,colWidths=[0.7*inch,3.6*inch,2.4*inch])
    t.setStyle(TableStyle([("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8.5),("VALIGN",(0,0),(-1,-1),"TOP"),("GRID",(0,0),(-1,-1),0.25,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#eee"))]))
    return t
story.append(Paragraph("Track deliverables",h1))
story.append(Paragraph("What each track delivers, with one proof link per track.",small))
story.append(tbl(tracks[:5]))
story.append(PageBreak())
story.append(Paragraph("Track deliverables (continued)",h1))
story.append(tbl(tracks[5:]))
