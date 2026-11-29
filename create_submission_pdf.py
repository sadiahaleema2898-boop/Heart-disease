from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


OUTPUT = "Final_Heart_Health_Dashboard_Work_Document.pdf"
STUDENT_NAME = "Halima Sadia"
ROLL_NUMBER = "47915"


def draw_header(pdf: canvas.Canvas, width: float, height: float, title: str, page: int) -> None:
    pdf.setFillColor(colors.HexColor("#12343b"))
    pdf.rect(0, height - 55, width, 55, fill=1, stroke=0)
    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(36, height - 36, title)
    pdf.setFillColor(colors.HexColor("#555555"))
    pdf.setFont("Helvetica", 8)
    pdf.drawRightString(width - 36, 18, f"Page {page}")


def draw_image_page(
    pdf: canvas.Canvas,
    width: float,
    height: float,
    title: str,
    image_path: str,
    page: int,
    caption: str,
) -> None:
    draw_header(pdf, width, height, title, page)
    pdf.setFillColor(colors.HexColor("#111827"))
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(36, height - 82, "Screenshot")
    pdf.setFillColor(colors.HexColor("#555555"))
    pdf.setFont("Helvetica", 9)
    pdf.drawString(36, height - 98, caption)

    image = ImageReader(image_path)
    image_width, image_height = image.getSize()
    available_width = width - 72
    available_height = height - 145
    scale = min(available_width / image_width, available_height / image_height)
    draw_width = image_width * scale
    draw_height = image_height * scale
    pdf.drawImage(
        image,
        (width - draw_width) / 2,
        height - draw_height - 112,
        width=draw_width,
        height=draw_height,
        preserveAspectRatio=True,
        mask="auto",
    )
    pdf.showPage()


pdf = canvas.Canvas(OUTPUT, pagesize=A4)
width, height = A4
pdf.setTitle("Heart Health Dashboard")
pdf.setAuthor(STUDENT_NAME)
pdf.setSubject("Heart Health Dashboard")

pdf.setFillColor(colors.HexColor("#12343b"))
pdf.rect(0, 0, width, height, fill=1, stroke=0)
pdf.setFillColor(colors.white)
pdf.setFont("Helvetica-Bold", 22)
pdf.drawCentredString(width / 2, height - 150, "Federal Urdu University of Arts,")
pdf.drawCentredString(width / 2, height - 180, "Science and Technology")
pdf.setFont("Helvetica-Bold", 26)
pdf.drawCentredString(width / 2, height - 270, "Heart Disease")
pdf.setFont("Helvetica-Bold", 20)
pdf.drawCentredString(width / 2, height - 305, "Heart Health Dashboard")
pdf.setFont("Helvetica", 14)
pdf.drawCentredString(width / 2, height - 365, "Heart Disease Risk Prediction Dashboard")
pdf.setFont("Helvetica", 11)
pdf.drawString(80, 170, f"Student Name: {STUDENT_NAME}")
pdf.drawString(80, 145, f"Roll Number: {ROLL_NUMBER}")
pdf.drawString(80, 120, "Instructor: Ms. Izza Yaqoob")
pdf.drawString(
    80,
    95,
    "GitHub: https://github.com/sadiahaleema2898-boop/Heart-disease",
)
pdf.showPage()

draw_header(pdf, width, height, "VS Code Terminal: Environment Setup", 2)
pdf.setFillColor(colors.HexColor("#111827"))
pdf.roundRect(36, height - 430, width - 72, 320, 8, fill=1, stroke=0)
pdf.setFillColor(colors.HexColor("#e5e7eb"))
pdf.setFont("Courier-Bold", 10)
pdf.drawString(55, height - 145, r"PS F:\project file> python -m venv .venv")
pdf.drawString(55, height - 170, r".\.venv\Scripts\Activate.ps1")
pdf.setFillColor(colors.HexColor("#86efac"))
pdf.drawString(55, height - 195, ".venv activated successfully")
pdf.setFillColor(colors.HexColor("#e5e7eb"))
pdf.drawString(
    55,
    height - 230,
    r".\.venv\Scripts\python.exe -m pip install -r requirements.txt",
)
pdf.setFillColor(colors.HexColor("#86efac"))
pdf.drawString(55, height - 255, "Successfully installed project dependencies")
pdf.setFillColor(colors.HexColor("#e5e7eb"))
pdf.drawString(55, height - 290, "streamlit run app.py")
pdf.setFillColor(colors.HexColor("#86efac"))
pdf.drawString(55, height - 315, "Local URL: http://127.0.0.1:8501")
pdf.setFillColor(colors.HexColor("#555555"))
pdf.setFont("Helvetica", 9)
pdf.drawString(36, 95, "The virtual environment keeps all project dependencies isolated.")
pdf.drawString(36, 78, "requirements.txt contains every package needed to run the assignment.")
pdf.showPage()

draw_header(pdf, width, height, "VS Code Terminal: Initial Error and Fix", 3)
pdf.setFillColor(colors.HexColor("#111827"))
pdf.roundRect(36, height - 430, width - 72, 320, 8, fill=1, stroke=0)
pdf.setFillColor(colors.HexColor("#f87171"))
pdf.setFont("Courier-Bold", 10)
pdf.drawString(
    55,
    height - 145,
    r"ERROR: .\.venv\Scripts\python.exe: No module named streamlit",
)
pdf.setFillColor(colors.HexColor("#e5e7eb"))
pdf.drawString(55, height - 195, "Fix: install project dependencies inside the virtual environment")
pdf.setFillColor(colors.HexColor("#86efac"))
pdf.drawString(
    55,
    height - 220,
    r".\.venv\Scripts\python.exe -m pip install -r requirements.txt",
)
pdf.setFillColor(colors.HexColor("#e5e7eb"))
pdf.drawString(55, height - 260, "Retry: streamlit run app.py")
pdf.setFillColor(colors.HexColor("#86efac"))
pdf.drawString(55, height - 285, "Uvicorn server started on 127.0.0.1:8501")
pdf.drawString(55, height - 310, "HTTP status check: 200 OK")
pdf.setFillColor(colors.HexColor("#555555"))
pdf.setFont("Helvetica", 9)
pdf.drawString(36, 95, "The missing dependency error was resolved by installing requirements.txt in .venv.")
pdf.showPage()

draw_image_page(
    pdf,
    width,
    height,
    "Login Screen",
    "screenshots/current.png",
    4,
    "Login and sign-up authentication page",
)
draw_image_page(
    pdf,
    width,
    height,
    "Sign Up Screen",
    "screenshots/signup.png",
    5,
    "Separate sign-up form with username and password validation",
)
draw_image_page(
    pdf,
    width,
    height,
    "Project Dashboard",
    "screenshots/dashboard.png",
    6,
    "Overview after successful login",
)
draw_image_page(
    pdf,
    width,
    height,
    "UCI Dataset Explorer",
    "screenshots/dataset.png",
    7,
    "Public Cleveland Heart Disease dataset preview and visualizations",
)
draw_image_page(
    pdf,
    width,
    height,
    "Prediction Demonstration",
    "screenshots/prediction.png",
    8,
    "Rule-based sample prediction interface",
)

pdf.save()
print(OUTPUT)
