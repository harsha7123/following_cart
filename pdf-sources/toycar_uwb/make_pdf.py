import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle, Preformatted, KeepTogether
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Toy_Car_UWB_Follower_Build_Guide.pdf")
NAVY, TEAL, GREY, LIGHT, RED = (colors.HexColor(c) for c in ("#0f3d5e", "#1f8a70", "#555555", "#eef4f8", "#c62828"))
ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Title"], fontSize=23, leading=28, textColor=NAVY, alignment=0)
PT = ParagraphStyle("PT", parent=ss["Title"], fontSize=17, leading=21, textColor=NAVY, alignment=0, spaceAfter=4)
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=12, leading=15, textColor=TEAL, spaceBefore=8, spaceAfter=3)
TAG = ParagraphStyle("TAG", parent=ss["Normal"], fontSize=9.5, textColor=GREY, leading=13, spaceAfter=6)
B = ParagraphStyle("B", parent=ss["Normal"], fontSize=9.4, leading=13.2, spaceAfter=4)
BUL = ParagraphStyle("BUL", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=2)
SM = ParagraphStyle("SM", parent=B, fontSize=8.0, leading=10.3, spaceAfter=0)
SMB = ParagraphStyle("SMB", parent=SM, fontName="Helvetica-Bold", textColor=colors.white)
CODE = ParagraphStyle("CODE", parent=ss["Code"], fontSize=7.5, leading=9.4, leftIndent=4, spaceBefore=4, spaceAfter=8)
WARN = ParagraphStyle("WARN", parent=B, backColor=colors.HexColor("#fdecea"), borderColor=RED, borderWidth=0.6, borderPadding=6, spaceBefore=6, spaceAfter=8)
R = "Rs."


def bl(items):
    return [Paragraph(i, BUL, bulletText="-") for i in items]


def nl(items):
    return [Paragraph(f"{n+1}. {t}", BUL) for n, t in enumerate(items)]


def a(url, text):
    return f'<link href="{url}" color="#1a5fb4"><u>{text}</u></link>'


def dp(asin, text="Open on Amazon.in"):
    return a(f"https://www.amazon.in/dp/{asin}", text)


def srch(q, text="Search on Amazon.in"):
    return a("https://www.amazon.in/s?k=" + q.replace(" ", "+"), text)


def table(rows, widths):
    data = [[Paragraph(c, SMB if r == 0 else SM) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c4cc")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t


def img(n, w):
    p = os.path.join(HERE, "img", n)
    iw, ih = ImageReader(p).getSize()
    return Image(p, width=w, height=w * ih / iw)


def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(GREY)
    c.drawString(18 * mm, 10 * mm, "Toy-Car UWB Follower - prototype build guide (Dec 2026)")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()

