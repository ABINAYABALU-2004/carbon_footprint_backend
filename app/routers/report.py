from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(month, data):
    file_path = f"reports/report_{month}.pdf"

    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph(f"Carbon Report - {month}", styles["Title"]))
    content.append(Paragraph(f"Total Emission: {data['total']} kg CO2", styles["Normal"]))
    content.append(Paragraph(f"Electricity: {data['electricity']} kg", styles["Normal"]))
    content.append(Paragraph(f"Petrol: {data['petrol']} kg", styles["Normal"]))
    content.append(Paragraph(f"Water: {data['water']} kg", styles["Normal"]))

    doc.build(content)

    return file_path
from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter(prefix="/report", tags=["Report"])

@router.get("/download")
async def download_report(month: str):

    # 🔴 TEMP data (later DB use pannuvom)
    data = {
        "total": 120,
        "electricity": 50,
        "petrol": 40,
        "water": 30
    }

    file_path = generate_pdf(month, data)

    return FileResponse(
        path=file_path,
        filename=f"Carbon_Report_{month}.pdf",
        media_type='application/pdf'
    )