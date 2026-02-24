from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from datetime import datetime


def generate_pdf(kpis):
    filename = f"reports/sales_report_{datetime.now().date()}.pdf"
    c = canvas.Canvas(filename, pagesize=A4)

    c.drawString(50, 800, "Sales Intelligence Report")
    c.drawString(50, 780, f"Generated on: {datetime.now()}")

    y = 740
    for key, value in kpis.items():
        if isinstance(value, (int, float)):
            c.drawString(50, y, f"{key}: {value:,.2f}")
            y -= 20

    c.save()
    return filename