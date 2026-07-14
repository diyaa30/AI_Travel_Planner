from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import darkblue


def create_pdf(plan, filename="travel_plan.pdf"):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER
    title_style.textColor = darkblue

    heading_style = styles["Heading2"]
    heading_style.textColor = darkblue

    body_style = styles["BodyText"]

    story = []

    # Title
    story.append(Paragraph("✈️ AI Travel Planner", title_style))
    story.append(Spacer(1, 20))

    for line in plan.split("\n"):

        line = line.strip()

        if not line:
            story.append(Spacer(1, 8))
            continue

        if line.startswith("#"):

            heading = line.replace("#", "").strip()

            story.append(Paragraph(heading, heading_style))
            story.append(Spacer(1, 8))

        else:

            story.append(Paragraph(line, body_style))

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "<b>Thank you for using AI Travel Planner!</b>",
            body_style
        )
    )

    doc.build(story)

    return filename