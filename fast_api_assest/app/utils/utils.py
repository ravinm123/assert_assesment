from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

def generate_pdf_report(assets, file_path):
    doc = SimpleDocTemplate(file_path)
    data = [["ID", "Name", "Category", "Purchase Date"]]

    for asset in assets:
        data.append([asset["id"], asset["name"], asset["category"], str(asset["purchase_date"])])

    table = Table(data)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.grey),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
    ]))

    doc.build([table])
