"""
PDF Certificate Generator utility using ReportLab.
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.pdfgen import canvas

def generate_pdf_certificate(user_name: str, level: str, xp: int, output_path: str = None) -> str:
    """
    Generates a PDF certificate of achievement and saves it to output_path.
    Returns absolute file path of generated PDF.
    """
    if not output_path:
        docs_dir = os.path.expanduser("~/Documents")
        if not os.path.exists(docs_dir):
            docs_dir = os.getcwd()
        output_path = os.path.join(docs_dir, f"PyMaster_Certificate_{user_name.replace(' ', '_')}.pdf")

    # Dimensions for landscape letter page (11 x 8.5 inches in points: 792 x 612)
    width, height = landscape(letter)
    c = canvas.Canvas(output_path, pagesize=landscape(letter))

    # Outer decorative border
    c.setLineWidth(5)
    c.setStrokeColor(colors.HexColor("#6C5CE7")) # Purple border
    c.rect(20, 20, width - 40, height - 40)

    # Inner thin border
    c.setLineWidth(1.5)
    c.setStrokeColor(colors.HexColor("#00CEC9")) # Cyan inner border
    c.rect(30, 30, width - 60, height - 60)

    # Header Ribbon Background
    c.setFillColor(colors.HexColor("#1E1E2E"))
    c.rect(32, height - 120, width - 64, 80, fill=True, stroke=False)

    # Header Title
    c.setFillColor(colors.HexColor("#6C5CE7"))
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(width / 2.0, height - 80, "PyMaster AI Learning Platform")

    c.setFillColor(colors.HexColor("#00CEC9"))
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width / 2.0, height - 105, "CERTIFICATE OF ACHIEVEMENT")

    # Main Body Text
    c.setFillColor(colors.HexColor("#2D3436"))
    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2.0, height - 170, "This is to proudly certify that")

    # Student Name
    c.setFillColor(colors.HexColor("#6C5CE7"))
    c.setFont("Helvetica-Bold", 32)
    c.drawCentredString(width / 2.0, height - 225, user_name)

    # Course Completion Details
    c.setFillColor(colors.HexColor("#2D3436"))
    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2.0, height - 270, f"has successfully completed the comprehensive Python course at the {level} Level")
    
    c.drawCentredString(width / 2.0, height - 295, "demonstrating mastery in Core Concepts, Object-Oriented Programming, Data Structures & AI Integration.")

    # Gamification Stats Ribbon
    c.setFillColor(colors.HexColor("#F8F9FA"))
    c.roundRect(150, height - 375, width - 300, 50, 10, fill=True, stroke=True)
    
    c.setFillColor(colors.HexColor("#6C5CE7"))
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width / 2.0, height - 355, f"🏆 Earned Experience: {xp:,} XP   |   🎖️ Distinction: Diamond Python Developer")

    # Date and Signature
    current_date = datetime.now().strftime("%B %d, %Y")
    
    # Left: Issue Date
    c.setFillColor(colors.HexColor("#2D3436"))
    c.setFont("Helvetica-Bold", 12)
    c.drawString(80, 80, f"Date Issued: {current_date}")
    c.setLineWidth(1)
    c.setStrokeColor(colors.HexColor("#A0A0C0"))
    c.line(80, 70, 260, 70)
    c.setFont("Helvetica", 10)
    c.drawString(80, 55, "Verified Digital Credential")

    # Right: Signature Seal
    c.setFont("Helvetica-Bold", 12)
    c.drawRightString(width - 80, 80, "Guido van Rossum (Honorary AI Seal)")
    c.line(width - 260, 70, width - 80, 70)
    c.setFont("Helvetica", 10)
    c.drawRightString(width - 80, 55, "Chief Academic Director, PyMaster AI")

    # Watermark Badge Seal in Bottom Center
    c.setFillColor(colors.HexColor("#6C5CE7"))
    c.circle(width / 2.0, 85, 30, fill=True, stroke=True)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width / 2.0, 80, "★ PASSED ★")

    c.save()
    return output_path
