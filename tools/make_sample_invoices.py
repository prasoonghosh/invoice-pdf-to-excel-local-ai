# Recreates the 10 fake sample invoices in invoices/ and their correct answers.
# Run from the repo root: python tools/make_sample_invoices.py  (needs: pip install reportlab)
import random, json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
random.seed(7)
vendors=[("Northwind Office Supplies","Chicago, IL"),("Bluepeak Cloud Services","Austin, TX"),("Greenleaf Catering Co.","Portland, OR"),("Summit IT Hardware","Denver, CO"),("Harbor Print & Design","Boston, MA"),("Atlas Logistics LLC","Atlanta, GA"),("Maple Cleaning Services","Columbus, OH"),("Orbit Software Ltd","Seattle, WA"),("Crescent Electric","Phoenix, AZ"),("Pinecrest Furniture","Nashville, TN")]
items=["Printer paper (box)","Toner cartridge","Cloud storage 1TB (monthly)","Team lunch platter","Laptop stand","USB-C dock","Business cards (500)","Freight shipping","Office deep clean","Software license (annual)","LED panel install","Ergonomic chair","Desk lamp","Consulting hour"]
truth=[]
for i,(v,city) in enumerate(vendors):
    n=random.randint(2,4); lines=[]
    for it in random.sample(items,n):
        q=random.randint(1,12); p=round(random.uniform(8,450),2); lines.append((it,q,p,round(q*p,2)))
    sub=round(sum(l[3] for l in lines),2); tax=round(sub*0.08,2); tot=round(sub+tax,2)
    no=f"INV-{2026}{random.randint(1000,9999)}"; date=f"2026-{random.randint(1,11):02d}-{random.randint(1,28):02d}"
    c=canvas.Canvas(f"invoices/invoice_{i+1:02d}.pdf",pagesize=A4); W,H=A4
    style=i%3
    if style==0:
        c.setFont("Helvetica-Bold",20); c.drawString(50,H-60,v); c.setFont("Helvetica",10); c.drawString(50,H-78,city)
        c.drawRightString(W-50,H-60,"INVOICE"); c.drawRightString(W-50,H-78,f"Invoice #: {no}"); c.drawRightString(W-50,H-92,f"Date: {date}")
    elif style==1:
        c.setFont("Helvetica",10); c.drawString(50,H-50,f"Invoice number {no}   |   Issued {date}"); c.setFont("Helvetica-Bold",16); c.drawString(50,H-80,"Bill from: "+v); c.setFont("Helvetica",10); c.drawString(50,H-96,city)
    else:
        c.setFont("Times-Bold",18); c.drawCentredString(W/2,H-60,"TAX INVOICE"); c.setFont("Times-Roman",11); c.drawCentredString(W/2,H-78,f"{v}, {city}"); c.drawString(50,H-110,f"Ref: {no}"); c.drawRightString(W-50,H-110,f"Invoice date {date}")
    c.setFont("Helvetica",10); c.drawString(50,H-140,"Bill to: Quanta Demo Co., 12 Sample Street, Springfield")
    y=H-180; c.setFont("Helvetica-Bold",10)
    for x,t in [(50,"Description"),(320,"Qty"),(380,"Unit price"),(480,"Amount")]: c.drawString(x,y,t)
    c.setFont("Helvetica",10)
    for it,q,p,a in lines:
        y-=18; c.drawString(50,y,it); c.drawString(320,y,str(q)); c.drawString(380,y,f"${p:,.2f}"); c.drawString(480,y,f"${a:,.2f}")
    y-=30; c.drawString(380,y,"Subtotal"); c.drawString(480,y,f"${sub:,.2f}"); y-=16; c.drawString(380,y,"Tax (8%)"); c.drawString(480,y,f"${tax:,.2f}")
    y-=18; c.setFont("Helvetica-Bold",11); c.drawString(380,y,"Total due"); c.drawString(480,y,f"${tot:,.2f}"); c.save()
    truth.append(dict(file=f"invoice_{i+1:02d}.pdf",vendor=v,invoice_number=no,date=date,subtotal=sub,tax=tax,total=tot,n_items=n))
json.dump(truth,open("tools/expected_results.json","w"),indent=1)
