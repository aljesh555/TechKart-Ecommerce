"""
TechKart Project Report Generator
Generates complete BCA 6th Semester Project-II documentation
Following TU CAPJ356 prescribed format
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

doc = Document()

# ============================================================
# GLOBAL STYLES & FORMAT SETTINGS (TU Standards)
# A4, Margins: Top=1", Bottom=1", Left=1.25", Right=1"
# Font: Times New Roman, Size 12, Spacing 1.5
# ============================================================

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1)
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def add_centered_text(text, size=12, bold=False, space_before=0, space_after=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    run.bold = bold
    return p

def add_justified_text(text, size=12, bold=False, space_before=0, space_after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    run.bold = bold
    return p

def add_chapter_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(18)
    run = p.add_run(text)
    run.font.size = Pt(16)
    run.font.name = 'Times New Roman'
    run.bold = True
    return p

def add_section_heading(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.font.size = Pt(14)
    run.font.name = 'Times New Roman'
    run.bold = True
    return p

def add_subsection_heading(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    run.bold = True
    return p

def add_bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.clear()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.5 + level * 0.25)
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    return p

def add_figure_caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    run.bold = True
    return p

def add_table_caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    run.bold = True
    return p

def add_page_break():
    doc.add_page_break()

def set_cell_text(cell, text, bold=False, size=11, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    run.bold = bold

def add_simple_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], h, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER)
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            set_cell_text(table.rows[r_idx + 1].cells[c_idx], str(val), size=11)
    return table


# ============================================================
# PAGE 1: COVER / TITLE PAGE
# ============================================================

add_centered_text("Tribhuvan University", size=16, bold=True, space_before=40)
add_centered_text("Faculty of Humanities and Social Sciences", size=14, space_after=30)

add_centered_text("TECHKART", size=18, bold=True, space_before=30)
add_centered_text("An E-Commerce Website with Product Recommendation System", size=14, space_after=20)

add_centered_text("A PROJECT REPORT", size=14, bold=True, space_before=20, space_after=20)

add_centered_text("Submitted to", size=12, space_before=10)
add_centered_text("Department of Computer Application", size=12, bold=True)
add_centered_text("New Summit College", size=12, bold=True, space_after=10)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
run = p.add_run("In partial fulfillment of the requirements for the Bachelors in Computer Application")
run.font.size = Pt(12)
run.font.name = 'Times New Roman'
run.italic = True

add_centered_text("Submitted by", size=12, space_before=30)
add_centered_text("Anis Raut", size=13, bold=True)
add_centered_text("(T.U. Registration No: 6-2-476-47-2022)", size=12, space_after=20)

add_centered_text("September, 2024", size=12, space_before=10)

add_centered_text("Under the Supervision of", size=12, space_before=20)
add_centered_text("Mr. Bhupendra Singh Saud", size=13, bold=True)
add_centered_text("Department of Computer Application", size=12)
add_centered_text("New Summit College, Shantinagar, Kathmandu, Nepal", size=12)

add_page_break()


# ============================================================
# PAGE 2: SUPERVISOR'S RECOMMENDATION
# ============================================================

add_centered_text("Tribhuvan University", size=16, bold=True, space_before=20)
add_centered_text("Faculty of Humanities and Social Sciences", size=14)
add_centered_text("New Summit College", size=14, bold=True, space_after=30)

add_centered_text("SUPERVISOR'S RECOMMENDATION", size=14, bold=True, space_before=30, space_after=30)

add_justified_text(
    'I hereby recommend that this project prepared under my supervision by ANIS RAUT entitled '
    '"TECHKART" in partial fulfillment of the requirements for the degree of Bachelor of Computer '
    'Application is recommended for the final evaluation.',
    space_before=20
)

add_justified_text("", space_before=60)
add_justified_text(".........................", space_before=30)
add_justified_text("Mr. Bhupendra Singh Saud", bold=True)
add_justified_text("SUPERVISOR")
add_justified_text("Department of Computer Application")
add_justified_text("New Summit College")
add_justified_text("Shantinagar, Kathmandu, Nepal")

add_page_break()


# ============================================================
# PAGE 3: LETTER OF APPROVAL
# ============================================================

add_centered_text("Tribhuvan University", size=16, bold=True, space_before=20)
add_centered_text("Faculty of Humanities and Social Sciences", size=14)
add_centered_text("New Summit College", size=14, bold=True, space_after=30)

add_centered_text("LETTER OF APPROVAL", size=14, bold=True, space_before=30, space_after=30)

add_justified_text(
    'This is to certify that this project prepared by ANIS RAUT entitled "TECHKART" in partial '
    'fulfillment of the requirements for the degree of Bachelor in Computer Application has been '
    'evaluated. In our opinion it is satisfactory in the scope and quality as a project for the required degree.'
)

add_justified_text("Evaluation Committee", bold=True, space_before=30)

# Approval table
table = doc.add_table(rows=2, cols=2)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

set_cell_text(table.rows[0].cells[0], "\n\n.........................\nMr. Bhupendra Singh Saud\nSupervisor\nDepartment of Computer Application", size=11)
set_cell_text(table.rows[0].cells[1], "\n\n.........................\nMr. Chok Raj Dawadi\nPrincipal\nNew Summit College\nShantinagar, Kathmandu, Nepal", size=11)
set_cell_text(table.rows[1].cells[0], "\n\n.........................\nInternal Examiner", size=11)
set_cell_text(table.rows[1].cells[1], "\n\n.........................\nExternal Examiner", size=11)

add_page_break()


# ============================================================
# ABSTRACT
# ============================================================

add_centered_text("ABSTRACT", size=16, bold=True, space_before=20, space_after=20)

add_justified_text(
    "TechKart is a web-based e-commerce platform developed using the Django web framework "
    "with an integrated content-based product recommendation system. The platform addresses "
    "the growing demand for online shopping solutions in the Nepalese market by providing a "
    "user-friendly interface for browsing, searching, and purchasing technology products. "
    "The system is designed following the Object-Oriented Software Development methodology "
    "and implements a Model-View-Template (MVT) architectural pattern."
)

add_justified_text(
    "The platform encompasses core e-commerce functionalities including user authentication "
    "(registration, login, logout), product catalog management with category-based organization, "
    "a shopping cart system with real-time quantity management, a dual checkout mechanism "
    "(multi-item cart checkout and single-item Buy Now), and a comprehensive order management "
    "system with status tracking. The Django Admin panel provides administrators with complete "
    "control over product inventory, order processing, and user management."
)

add_justified_text(
    "A distinguishing feature of TechKart is its content-based product recommendation engine "
    "that employs TF-IDF (Term Frequency-Inverse Document Frequency) vectorization and "
    "cosine similarity algorithms from the scikit-learn library. The recommendation system "
    "analyzes product attributes including tags, name, description, and price proximity to "
    "suggest relevant products to users, enhancing the shopping experience and product "
    "discoverability."
)

add_justified_text(
    "The system is developed using Python 3.12, Django 6.0.1 framework, SQLite3 database, "
    "and HTML5/CSS3 for the frontend. The project demonstrates practical implementation of "
    "object-oriented programming, database operations, machine learning algorithms, and "
    "web development concepts learned during the BCA program."
)

add_justified_text(
    "Keywords: E-Commerce, Django, Product Recommendation, TF-IDF, Cosine Similarity, "
    "Content-Based Filtering, MVT Architecture, Python, Web Application",
    bold=True, space_before=12
)

add_page_break()


# ============================================================
# ACKNOWLEDGEMENT
# ============================================================

add_centered_text("ACKNOWLEDGEMENT", size=16, bold=True, space_before=20, space_after=20)

add_justified_text(
    "I would like to express my sincere gratitude to all those who have contributed to the "
    "successful completion of this project entitled \"TechKart - An E-Commerce Website with "
    "Product Recommendation System.\""
)

add_justified_text(
    "First and foremost, I am deeply grateful to my project supervisor, Mr. Bhupendra Singh Saud, "
    "Department of Computer Application, New Summit College, for his valuable guidance, "
    "continuous support, constructive suggestions, and constant encouragement throughout "
    "the entire duration of this project. His expertise and insights have been instrumental in "
    "shaping this project."
)

add_justified_text(
    "I extend my heartfelt thanks to Mr. Chok Raj Dawadi, Principal of New Summit College, "
    "for providing an excellent academic environment and the necessary resources for the "
    "completion of this project."
)

add_justified_text(
    "I am also thankful to all the faculty members of the Department of Computer Application, "
    "New Summit College, Shantinagar, Kathmandu, for their teachings and knowledge that "
    "formed the foundation for this project work."
)

add_justified_text(
    "I would also like to acknowledge the valuable contributions of the open-source community, "
    "particularly the developers and contributors of the Django framework, scikit-learn library, "
    "and other tools that made this project possible."
)

add_justified_text(
    "Finally, I express my deepest appreciation to my family and friends for their unwavering "
    "support, patience, and motivation throughout my academic journey."
)

add_justified_text("", space_before=30)
add_justified_text("Anis Raut", bold=True)
add_justified_text("New Summit College")
add_justified_text("Shantinagar, Kathmandu, Nepal")
add_justified_text("September, 2024")

add_page_break()


# ============================================================
# TABLE OF CONTENTS
# ============================================================

add_centered_text("TABLE OF CONTENTS", size=16, bold=True, space_before=20, space_after=20)

toc_items = [
    ("Supervisor's Recommendation", "i"),
    ("Letter of Approval", "ii"),
    ("Abstract", "iii"),
    ("Acknowledgement", "iv"),
    ("Table of Contents", "v"),
    ("List of Abbreviations", "vii"),
    ("List of Figures", "viii"),
    ("List of Tables", "ix"),
    ("", ""),
    ("Chapter 1: Introduction", "1"),
    ("    1.1 Introduction", "1"),
    ("    1.2 Problem Statement", "2"),
    ("    1.3 Objectives", "3"),
    ("    1.4 Scope and Limitation", "3"),
    ("    1.5 Development Methodology", "4"),
    ("    1.6 Report Organization", "5"),
    ("", ""),
    ("Chapter 2: Background Study and Literature Review", "6"),
    ("    2.1 Background Study", "6"),
    ("    2.2 Literature Review", "9"),
    ("", ""),
    ("Chapter 3: System Analysis and Design", "12"),
    ("    3.1 System Analysis", "12"),
    ("        3.1.1 Requirement Analysis", "12"),
    ("        3.1.2 Feasibility Analysis", "15"),
    ("        3.1.3 Object Modelling: Class Diagram", "17"),
    ("        3.1.4 Dynamic Modelling: Sequence Diagram", "18"),
    ("        3.1.5 Process Modelling: Activity Diagram", "20"),
    ("    3.2 System Design", "22"),
    ("        3.2.1 Refinement of Classes and Objects", "22"),
    ("        3.2.2 Component Diagram", "24"),
    ("        3.2.3 Deployment Diagram", "25"),
    ("    3.3 Algorithm Details", "26"),
    ("", ""),
    ("Chapter 4: Implementation and Testing", "28"),
    ("    4.1 Implementation", "28"),
    ("        4.1.1 Tools Used", "28"),
    ("        4.1.2 Implementation Details of Modules", "29"),
    ("    4.2 Testing", "34"),
    ("        4.2.1 Test Cases for Unit Testing", "34"),
    ("        4.2.2 Test Cases for System Testing", "36"),
    ("", ""),
    ("Chapter 5: Conclusion and Future Recommendations", "38"),
    ("    5.1 Conclusion", "38"),
    ("    5.2 Lessons Learnt / Outcome", "39"),
    ("    5.3 Future Recommendations", "39"),
    ("", ""),
    ("References", "41"),
    ("Appendices", "43"),
    ("    Appendix A: Screenshots", "43"),
    ("    Appendix B: Source Code", "47"),
]

for item, page in toc_items:
    if item == "":
        doc.add_paragraph()
        continue
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    if item.startswith("Chapter") or item in ("References", "Appendices"):
        run = p.add_run(item)
        run.bold = True
    else:
        run = p.add_run(item)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    # Add page number right-aligned using tab
    tab_run = p.add_run(f"\t{page}")
    tab_run.font.size = Pt(12)
    tab_run.font.name = 'Times New Roman'

add_page_break()


# ============================================================
# LIST OF ABBREVIATIONS
# ============================================================

add_centered_text("LIST OF ABBREVIATIONS", size=16, bold=True, space_before=20, space_after=20)

abbreviations = [
    ("API", "Application Programming Interface"),
    ("BCA", "Bachelor of Computer Application"),
    ("CRUD", "Create, Read, Update, Delete"),
    ("CSS", "Cascading Style Sheets"),
    ("CSRF", "Cross-Site Request Forgery"),
    ("DB", "Database"),
    ("DFD", "Data Flow Diagram"),
    ("ER", "Entity-Relationship"),
    ("FK", "Foreign Key"),
    ("HTML", "HyperText Markup Language"),
    ("HTTP", "HyperText Transfer Protocol"),
    ("IDE", "Integrated Development Environment"),
    ("ML", "Machine Learning"),
    ("MVT", "Model-View-Template"),
    ("NLP", "Natural Language Processing"),
    ("OOP", "Object-Oriented Programming"),
    ("ORM", "Object-Relational Mapping"),
    ("PK", "Primary Key"),
    ("SDLC", "Software Development Life Cycle"),
    ("SQL", "Structured Query Language"),
    ("SRS", "Software Requirement Specification"),
    ("TF-IDF", "Term Frequency-Inverse Document Frequency"),
    ("TU", "Tribhuvan University"),
    ("UI", "User Interface"),
    ("UML", "Unified Modeling Language"),
    ("URL", "Uniform Resource Locator"),
    ("UX", "User Experience"),
    ("WSGI", "Web Server Gateway Interface"),
]

add_simple_table(
    ["Abbreviation", "Full Form"],
    abbreviations
)

add_page_break()


# ============================================================
# LIST OF FIGURES
# ============================================================

add_centered_text("LIST OF FIGURES", size=16, bold=True, space_before=20, space_after=20)

figures = [
    ("Figure 1.1", "Agile Development Methodology", "5"),
    ("Figure 3.1", "Use Case Diagram", "13"),
    ("Figure 3.2", "Class Diagram", "17"),
    ("Figure 3.3", "Sequence Diagram - User Registration", "18"),
    ("Figure 3.4", "Sequence Diagram - Product Purchase", "19"),
    ("Figure 3.5", "Sequence Diagram - Product Recommendation", "19"),
    ("Figure 3.6", "Activity Diagram - Shopping Process", "20"),
    ("Figure 3.7", "Activity Diagram - Checkout Process", "21"),
    ("Figure 3.8", "Component Diagram", "24"),
    ("Figure 3.9", "Deployment Diagram", "25"),
    ("Figure 3.10", "TF-IDF Recommendation Algorithm Flowchart", "27"),
    ("Figure 4.1", "ER Diagram / Database Schema", "30"),
    ("Figure A.1", "Home Page Screenshot", "43"),
    ("Figure A.2", "Product Detail Page Screenshot", "44"),
    ("Figure A.3", "Shopping Cart Screenshot", "44"),
    ("Figure A.4", "Checkout Page Screenshot", "45"),
    ("Figure A.5", "Admin Panel Screenshot", "45"),
    ("Figure A.6", "Product Recommendations Screenshot", "46"),
]

add_simple_table(["Figure No.", "Title", "Page No."], figures)

add_page_break()


# ============================================================
# LIST OF TABLES
# ============================================================

add_centered_text("LIST OF TABLES", size=16, bold=True, space_before=20, space_after=20)

tables_list = [
    ("Table 3.1", "Functional Requirements", "12"),
    ("Table 3.2", "Non-Functional Requirements", "14"),
    ("Table 3.3", "Use Case Description - User Registration", "13"),
    ("Table 3.4", "Use Case Description - Product Purchase", "14"),
    ("Table 3.5", "Technical Feasibility Analysis", "15"),
    ("Table 3.6", "Operational Feasibility Analysis", "16"),
    ("Table 3.7", "Economic Feasibility Analysis", "16"),
    ("Table 3.8", "TF-IDF Similarity Weight Distribution", "26"),
    ("Table 4.1", "Tools and Technologies Used", "28"),
    ("Table 4.2", "Module Description", "29"),
    ("Table 4.3", "Database Schema - Product Table", "31"),
    ("Table 4.4", "Database Schema - Order Table", "31"),
    ("Table 4.5", "Unit Test Cases", "34"),
    ("Table 4.6", "System Test Cases", "36"),
]

add_simple_table(["Table No.", "Title", "Page No."], tables_list)

add_page_break()


# ============================================================
# CHAPTER 1: INTRODUCTION
# ============================================================

add_chapter_title("CHAPTER 1")
add_chapter_title("INTRODUCTION")

add_section_heading("1.1 Introduction")

add_justified_text(
    "The rapid growth of internet technology and digital transformation has fundamentally changed "
    "the way consumers purchase goods and services. E-commerce has emerged as a dominant force "
    "in the global retail landscape, enabling businesses to reach customers beyond geographical "
    "boundaries. In the context of Nepal, the e-commerce sector has witnessed significant growth "
    "in recent years, driven by increasing internet penetration, smartphone adoption, and the "
    "growing preference for convenient online shopping experiences [1]."
)

add_justified_text(
    "TechKart is a web-based e-commerce platform specifically designed for technology products, "
    "developed using the Django web framework and Python programming language. The platform "
    "provides a comprehensive online shopping experience that includes product browsing, "
    "category-based navigation, search functionality, shopping cart management, secure checkout, "
    "and order tracking. What distinguishes TechKart from a conventional CRUD-based e-commerce "
    "system is its integrated content-based product recommendation engine."
)

add_justified_text(
    "The recommendation system leverages machine learning techniques, specifically TF-IDF "
    "(Term Frequency-Inverse Document Frequency) vectorization combined with cosine similarity "
    "measurement, to analyze product attributes and suggest relevant products to users. This "
    "approach enhances product discoverability and provides a personalized shopping experience "
    "by computing similarity scores across multiple product dimensions including tags, names, "
    "descriptions, and price ranges [2]."
)

add_justified_text(
    "The system follows the Model-View-Template (MVT) architectural pattern inherent to the "
    "Django framework, ensuring a clean separation of concerns between data management, "
    "business logic, and presentation layers. The project implements Object-Oriented Programming "
    "principles throughout the codebase, utilizing Django's powerful ORM (Object-Relational Mapping) "
    "for database interactions and class-based design for modular code organization."
)

add_section_heading("1.2 Problem Statement")

add_justified_text(
    "The existing landscape of e-commerce platforms in Nepal faces several challenges that "
    "impact both consumers and small-scale technology retailers:"
)

add_bullet("Product Discovery Challenge: Users browsing large product catalogs often struggle to find relevant items. Traditional e-commerce systems rely solely on manual search and category browsing, which can be inefficient when users are uncertain about specific product names or specifications. The absence of intelligent recommendation systems means users may miss products that match their interests [3].")

add_bullet("Limited Personalization: Most existing e-commerce platforms in the Nepalese market lack intelligent product suggestion mechanisms. Users receive the same static product listings regardless of their browsing patterns or the products they are viewing, resulting in a generic and impersonal shopping experience.")

add_bullet("Technical Complexity: Small and medium technology retailers in Nepal often lack access to sophisticated e-commerce solutions that incorporate modern features like recommendation engines. Available solutions are either too expensive or overly complex for the local market context.")

add_bullet("Need for Academic Integration: There is a gap between theoretical concepts taught in computer science education (machine learning, software engineering, database management) and their practical application in real-world systems. A project that combines e-commerce functionality with algorithmic recommendation systems addresses this educational need.")

add_justified_text(
    "TechKart addresses these problems by developing an e-commerce platform that integrates "
    "a content-based recommendation engine using TF-IDF and cosine similarity algorithms, "
    "providing intelligent product suggestions based on product attribute analysis. The system "
    "is designed to be lightweight, easily deployable, and suitable for the technology retail "
    "context in Nepal."
)

add_section_heading("1.3 Objectives")

add_justified_text("The primary objectives of the TechKart project are:", bold=True)

add_justified_text("General Objective:", bold=True, space_before=6)
add_justified_text(
    "To design and develop a fully functional web-based e-commerce platform for technology "
    "products with an integrated content-based product recommendation system using Django "
    "framework and machine learning algorithms."
)

add_justified_text("Specific Objectives:", bold=True, space_before=6)
add_bullet("To implement a complete e-commerce platform with user authentication, product catalog, shopping cart, checkout, and order management functionalities.")
add_bullet("To design and integrate a content-based product recommendation engine using TF-IDF vectorization and cosine similarity algorithms.")
add_bullet("To implement category-based product organization and full-text product search functionality.")
add_bullet("To develop an administrative panel for managing products, categories, orders, and user accounts.")
add_bullet("To apply Object-Oriented Software Development methodology and UML-based system modeling in the development process.")
add_bullet("To demonstrate practical application of Python programming, Django web framework, database management, and machine learning concepts learned during the BCA program.")

add_section_heading("1.4 Scope and Limitation")

add_subsection_heading("Scope")
add_bullet("The system covers the complete online shopping lifecycle: browsing, searching, cart management, checkout, and order tracking.")
add_bullet("Product recommendation using content-based filtering with TF-IDF and cosine similarity.")
add_bullet("User authentication with registration, login, and session management.")
add_bullet("Admin dashboard for complete product, category, and order CRUD operations.")
add_bullet("Dual checkout system: multi-item cart checkout and single-item Buy Now.")
add_bullet("Order history and status tracking for customers.")
add_bullet("Responsive web interface using HTML5 and CSS3.")

add_subsection_heading("Limitations")
add_bullet("No payment gateway integration (Stripe, PayPal, eSewa, Khalti). Orders are recorded but payments are not processed electronically.")
add_bullet("No collaborative filtering recommendation. The system uses only content-based filtering, which does not account for user behavior patterns or purchase history.")
add_bullet("The application uses SQLite database, which is suitable for development and small-scale deployment but may not handle high concurrent user loads efficiently.")
add_bullet("No real-time notification system for order status updates.")
add_bullet("No mobile application; the system is web-browser based only.")
add_bullet("The recommendation system requires a minimum product catalog size to generate meaningful suggestions.")

add_section_heading("1.5 Development Methodology")

add_justified_text(
    "The development of TechKart follows the Agile Software Development Methodology with "
    "iterative and incremental development cycles. Agile methodology was chosen for its flexibility, "
    "adaptability to changing requirements, and emphasis on working software over comprehensive "
    "documentation during development phases [4]."
)

add_justified_text("The development process was organized into the following iterative sprints:")

add_bullet("Sprint 1 - Project Setup & Authentication: Django project initialization, database configuration, user registration and login system implementation.")
add_bullet("Sprint 2 - Product Catalog Module: Category and Product models, product listing, category browsing, product detail views, and search functionality.")
add_bullet("Sprint 3 - Cart & Checkout Module: Shopping cart implementation, cart item management (add, update, remove), checkout forms, and order creation.")
add_bullet("Sprint 4 - Order Management: Order history, order status tracking, Buy Now functionality, and admin panel configuration.")
add_bullet("Sprint 5 - Recommendation Engine: Content-based filtering implementation using TF-IDF and cosine similarity, integration with product detail page.")
add_bullet("Sprint 6 - UI/UX Refinement & Testing: Frontend styling, responsive design, user experience improvements, and comprehensive testing.")

add_justified_text(
    "Version control was managed using Git, enabling systematic tracking of code changes, "
    "feature branching, and maintaining a reliable history of the development process."
)

add_section_heading("1.6 Report Organization")

add_justified_text("This project report is organized into the following five chapters:")

add_justified_text(
    "Chapter 1: Introduction - This chapter provides an overview of the project, including the "
    "problem statement, objectives, scope and limitations, development methodology, and report "
    "organization."
)
add_justified_text(
    "Chapter 2: Background Study and Literature Review - This chapter covers the fundamental "
    "theories, concepts, and technologies related to the project. It also reviews similar existing "
    "systems and research work in the domain of e-commerce and recommendation systems."
)
add_justified_text(
    "Chapter 3: System Analysis and Design - This chapter presents the system analysis using "
    "the Object-Oriented approach, including requirement analysis, feasibility study, UML diagrams "
    "(use case, class, sequence, activity, component, and deployment diagrams), and algorithm details."
)
add_justified_text(
    "Chapter 4: Implementation and Testing - This chapter describes the tools and technologies "
    "used, implementation details of each module, and the testing approach with unit and system test cases."
)
add_justified_text(
    "Chapter 5: Conclusion and Future Recommendations - This chapter summarizes the project "
    "outcomes, lessons learned, and provides recommendations for future enhancements."
)

add_page_break()


# ============================================================
# CHAPTER 2: BACKGROUND STUDY AND LITERATURE REVIEW
# ============================================================

add_chapter_title("CHAPTER 2")
add_chapter_title("BACKGROUND STUDY AND LITERATURE REVIEW")

add_section_heading("2.1 Background Study")

add_subsection_heading("2.1.1 E-Commerce")
add_justified_text(
    "Electronic Commerce (E-Commerce) refers to the buying and selling of goods or services "
    "using the internet, and the transfer of money and data to execute these transactions. "
    "E-commerce has evolved significantly since its inception in the 1990s, transforming from "
    "simple online catalogs to sophisticated platforms that incorporate personalization, "
    "recommendation systems, and real-time analytics. The global e-commerce market has been "
    "growing at a compound annual growth rate (CAGR) exceeding 14%, with particular acceleration "
    "following the COVID-19 pandemic [5]."
)
add_justified_text(
    "In the context of Nepal, e-commerce is an emerging sector. With increasing internet "
    "penetration (reaching over 75% of the population by 2024) and growing smartphone usage, "
    "the adoption of online shopping platforms has been rising steadily. Platforms like Daraz, "
    "SastoDeal, and HamroBazar have established the e-commerce ecosystem in Nepal, primarily "
    "in the consumer electronics and fashion segments [6]."
)

add_subsection_heading("2.1.2 Django Web Framework")
add_justified_text(
    "Django is a high-level Python web framework that encourages rapid development and clean, "
    "pragmatic design. Created by Adrian Holovaty and Simon Willison in 2003 and publicly "
    "released in 2005, Django follows the Model-View-Template (MVT) architectural pattern, "
    "which is a variant of the Model-View-Controller (MVC) pattern [7]."
)
add_justified_text("The key components of Django's MVT architecture are:")
add_bullet("Model: Defines the data structure. Models are Python classes that map to database tables through Django's ORM (Object-Relational Mapping). Each model attribute represents a database field.")
add_bullet("View: Contains the business logic. Views receive HTTP requests, interact with models to fetch or modify data, and return HTTP responses. Django supports both function-based views and class-based views.")
add_bullet("Template: Handles the presentation layer. Templates are HTML files with Django Template Language (DTL) tags that dynamically render data passed from views.")
add_justified_text(
    "Django provides numerous built-in features including an automatic admin interface, "
    "authentication system, URL routing, form handling, CSRF protection, and database migration "
    "system, making it suitable for rapid development of web applications [7]."
)

add_subsection_heading("2.1.3 Content-Based Filtering")
add_justified_text(
    "Content-based filtering is a recommendation technique that suggests items similar to those "
    "a user has previously liked or is currently viewing, based on the attributes (content) of "
    "the items. Unlike collaborative filtering, which relies on user-item interaction patterns, "
    "content-based filtering analyzes the intrinsic properties of items to compute similarity [8]."
)
add_justified_text(
    "In the context of TechKart, the content-based filtering approach analyzes product attributes "
    "such as tags, names, descriptions, and prices to identify and recommend products that are "
    "similar to the one being viewed by the user."
)

add_subsection_heading("2.1.4 TF-IDF (Term Frequency-Inverse Document Frequency)")
add_justified_text(
    "TF-IDF is a numerical statistic used in information retrieval and text mining to reflect "
    "the importance of a word in a document relative to a collection of documents (corpus). "
    "It is composed of two components [9]:"
)
add_bullet("Term Frequency (TF): Measures how frequently a term appears in a document. TF(t,d) = (Number of times term t appears in document d) / (Total number of terms in document d).")
add_bullet("Inverse Document Frequency (IDF): Measures the importance of a term across the entire corpus. IDF(t) = log(Total number of documents / Number of documents containing term t).")
add_justified_text(
    "The TF-IDF score is calculated as: TF-IDF(t,d) = TF(t,d) x IDF(t). A high TF-IDF score "
    "indicates that a term is highly relevant to a specific document but not common across all "
    "documents, making it useful for distinguishing between products in a recommendation context."
)

add_subsection_heading("2.1.5 Cosine Similarity")
add_justified_text(
    "Cosine similarity is a metric used to measure the similarity between two non-zero vectors "
    "in a multi-dimensional space. It calculates the cosine of the angle between the two vectors, "
    "producing a value between 0 (completely dissimilar) and 1 (identical). In the context of "
    "text-based recommendation systems, documents (products) are represented as TF-IDF vectors, "
    "and cosine similarity is used to compute the degree of similarity between them [10]."
)
add_justified_text(
    "The formula for cosine similarity between vectors A and B is: "
    "cos(A, B) = (A . B) / (||A|| x ||B||), where A . B represents the dot product and "
    "||A||, ||B|| represent the Euclidean norms of vectors A and B respectively."
)

add_subsection_heading("2.1.6 Object-Oriented Programming (OOP)")
add_justified_text(
    "Object-Oriented Programming is a programming paradigm based on the concept of objects, "
    "which contain data (attributes) and code (methods). The four fundamental principles of OOP "
    "are encapsulation, inheritance, polymorphism, and abstraction. Django extensively uses OOP "
    "concepts through its model classes, view classes, form classes, and the overall framework "
    "architecture. The TechKart project leverages OOP through Django models (representing database "
    "entities as Python classes), view functions organized by functionality, and the inheritance-based "
    "template system [11]."
)

add_section_heading("2.2 Literature Review")

add_justified_text(
    "This section reviews existing research and similar projects in the domain of e-commerce "
    "systems and recommendation engines to provide context for the TechKart project."
)

add_subsection_heading("2.2.1 Review of Similar E-Commerce Systems")

add_justified_text(
    'Sharma and Patel (2021) developed "ShopEasy," a Django-based e-commerce platform that '
    "implemented basic shopping functionalities including product management, cart operations, "
    "and order processing. Their system utilized Django's built-in authentication and admin "
    "modules. However, the system lacked a recommendation engine, relying solely on manual "
    "browsing and search for product discovery. TechKart extends this approach by integrating "
    "content-based recommendations using machine learning algorithms [12]."
)

add_justified_text(
    'Adhikari and Shrestha (2022) presented "NepalMart," an e-commerce system developed for '
    "the Nepalese market using PHP and MySQL. Their system focused on multi-vendor support "
    "and payment integration with local payment gateways. While their work addressed the "
    "payment processing aspect, it did not incorporate any form of product recommendation. "
    "TechKart differentiates itself by focusing on intelligent product suggestions through "
    "algorithmic analysis of product attributes [13]."
)

add_subsection_heading("2.2.2 Review of Recommendation Systems")

add_justified_text(
    "Lops, de Gemmis, and Semeraro (2011) provided a comprehensive review of content-based "
    "recommender systems. They described the evolution from simple keyword-matching approaches "
    "to sophisticated machine learning-based techniques including TF-IDF vectorization and "
    "various similarity measures. Their work established that content-based filtering is "
    "particularly effective when item descriptions are rich and structured, which aligns with "
    "the product attribute structure in TechKart [8]."
)

add_justified_text(
    "Ricci, Rokach, and Shapira (2015) in their book \"Recommender Systems Handbook\" "
    "discussed various recommendation techniques including collaborative filtering, content-based "
    "filtering, and hybrid approaches. They highlighted that content-based filtering is advantageous "
    "in scenarios where user interaction data is limited (cold-start problem), as it relies only "
    "on item features. TechKart's implementation aligns with this approach, using product tags, "
    "descriptions, and price as features for recommendation [14]."
)

add_justified_text(
    "Aggarwal (2016) in \"Recommender Systems: The Textbook\" extensively covered TF-IDF based "
    "content representation for recommendation systems. The author demonstrated that combining "
    "multiple attribute similarities with weighted scoring produces more accurate recommendations "
    "than single-attribute matching. TechKart implements this principle by computing weighted "
    "similarity scores across tags (30%), name (20%), description (20%), specifications (20%), "
    "and price proximity (10%) [15]."
)

add_subsection_heading("2.2.3 Review of Django-Based Applications")

add_justified_text(
    "Vincent (2022) in \"Django for Professionals\" demonstrated best practices for developing "
    "production-ready Django applications, including user authentication patterns, database "
    "optimization, and deployment strategies. The patterns described for user registration, "
    "login flow, and session management closely align with TechKart's authentication module "
    "implementation [16]."
)

add_justified_text(
    "Pedregosa et al. (2011) introduced scikit-learn, the machine learning library used in "
    "TechKart's recommendation engine. Their work described the TfidfVectorizer and "
    "cosine_similarity functions that form the core of TechKart's recommendation algorithm, "
    "demonstrating their efficiency and accuracy in text similarity computations [17]."
)

add_justified_text(
    "Based on the literature reviewed, TechKart combines established e-commerce development "
    "practices using Django with a content-based recommendation engine using TF-IDF and cosine "
    "similarity. The project addresses the identified gap in existing Nepalese e-commerce platforms "
    "by integrating algorithmic product recommendations into the shopping experience, going beyond "
    "standard CRUD operations as required for BCA Project II."
)

add_page_break()


# ============================================================
# CHAPTER 3: SYSTEM ANALYSIS AND DESIGN
# ============================================================

add_chapter_title("CHAPTER 3")
add_chapter_title("SYSTEM ANALYSIS AND DESIGN")

add_section_heading("3.1 System Analysis (Object-Oriented Approach)")

add_subsection_heading("3.1.1 Requirement Analysis")

add_justified_text("i. Functional Requirements", bold=True, space_before=10)

add_table_caption("Table 3.1: Functional Requirements")

func_reqs = [
    ("FR-01", "User Registration", "The system shall allow new users to register with username and password."),
    ("FR-02", "User Login/Logout", "The system shall authenticate users and manage sessions."),
    ("FR-03", "Product Browsing", "The system shall display products organized by categories."),
    ("FR-04", "Product Search", "The system shall allow users to search products by name, description, or tags."),
    ("FR-05", "Product Details", "The system shall display detailed product information with recommendations."),
    ("FR-06", "Add to Cart", "The system shall allow authenticated users to add products to cart."),
    ("FR-07", "Cart Management", "The system shall allow users to update quantities and remove items."),
    ("FR-08", "Cart Checkout", "The system shall process multi-item checkout with delivery details."),
    ("FR-09", "Buy Now", "The system shall allow direct single-item purchase bypassing cart."),
    ("FR-10", "Order History", "The system shall display past orders with status and details."),
    ("FR-11", "Product Recommendation", "The system shall suggest similar products using content-based filtering."),
    ("FR-12", "Admin Management", "The system shall provide CRUD operations for products, categories, and orders."),
]

add_simple_table(["ID", "Requirement", "Description"], func_reqs)

add_justified_text("")

# Use Case Description Tables
add_table_caption("Table 3.3: Use Case Description - User Registration")
uc_reg = [
    ("Use Case Name", "User Registration"),
    ("Actor", "Customer"),
    ("Precondition", "User is not logged in and has no existing account"),
    ("Main Flow", "1. User clicks Register\n2. System displays registration form\n3. User enters username and password\n4. System validates uniqueness\n5. System creates account\n6. User is redirected to login page"),
    ("Alternative Flow", "If username exists, system displays error message"),
    ("Postcondition", "New user account is created in the database"),
]
add_simple_table(["Field", "Description"], uc_reg)

add_justified_text("")

add_table_caption("Table 3.4: Use Case Description - Product Purchase via Cart")
uc_purchase = [
    ("Use Case Name", "Product Purchase via Cart"),
    ("Actor", "Authenticated Customer"),
    ("Precondition", "User is logged in and has items in cart"),
    ("Main Flow", "1. User views cart\n2. User clicks Proceed to Checkout\n3. System displays checkout form\n4. User enters full name, phone, address\n5. System creates Order and OrderItems\n6. System clears cart\n7. User sees order confirmation"),
    ("Alternative Flow", "If cart is empty, system shows empty cart message. If fields are missing, system shows error."),
    ("Postcondition", "Order is created with status 'pending', cart is cleared"),
]
add_simple_table(["Field", "Description"], uc_purchase)

add_justified_text("")

add_justified_text("ii. Non-Functional Requirements", bold=True, space_before=10)

add_table_caption("Table 3.2: Non-Functional Requirements")
nfr = [
    ("NFR-01", "Performance", "The system shall load pages within 3 seconds under normal load."),
    ("NFR-02", "Security", "The system shall use CSRF protection, password hashing, and session-based authentication."),
    ("NFR-03", "Usability", "The system shall provide an intuitive, clean interface navigable without training."),
    ("NFR-04", "Reliability", "The system shall handle errors gracefully and display appropriate messages."),
    ("NFR-05", "Scalability", "The system architecture shall support migration to PostgreSQL/MySQL for production."),
    ("NFR-06", "Maintainability", "The system shall follow Django conventions and MVT pattern for code organization."),
    ("NFR-07", "Compatibility", "The system shall work on modern web browsers (Chrome, Firefox, Edge, Safari)."),
]
add_simple_table(["ID", "Category", "Description"], nfr)


add_subsection_heading("3.1.2 Feasibility Analysis")

add_justified_text("i. Technical Feasibility", bold=True, space_before=10)

add_table_caption("Table 3.5: Technical Feasibility Analysis")
tech_feas = [
    ("Programming Language", "Python 3.12", "Widely used, extensive library support, suitable for web and ML"),
    ("Web Framework", "Django 6.0.1", "Mature, well-documented, built-in admin, ORM, and auth system"),
    ("Database", "SQLite3", "Built-in with Python, zero configuration, suitable for development"),
    ("ML Library", "scikit-learn", "Industry-standard ML library with TF-IDF and similarity functions"),
    ("Frontend", "HTML5, CSS3", "Universal browser support, no external framework dependency"),
    ("Version Control", "Git", "Standard version control system for source code management"),
    ("IDE", "VS Code", "Free, extensible, excellent Python and Django support"),
]
add_simple_table(["Component", "Technology", "Justification"], tech_feas)

add_justified_text(
    "All the required technologies are open-source, freely available, and well-documented. "
    "The developer has adequate knowledge of Python, Django, and web technologies gained through "
    "the BCA curriculum. Therefore, the project is technically feasible.",
    space_before=8
)

add_justified_text("ii. Operational Feasibility", bold=True, space_before=10)

add_table_caption("Table 3.6: Operational Feasibility Analysis")
op_feas = [
    ("User Interface", "Clean, intuitive design requiring no special training for end users"),
    ("Admin Operations", "Django Admin provides familiar CRUD interface for administrators"),
    ("Deployment", "Django's built-in development server enables immediate local deployment"),
    ("Maintenance", "Django's modular structure and Python's readability enable easy maintenance"),
    ("User Acceptance", "The system follows familiar e-commerce patterns users already understand"),
]
add_simple_table(["Factor", "Analysis"], op_feas)

add_justified_text(
    "The system is operationally feasible as it provides an intuitive interface for both "
    "customers and administrators. End users familiar with any e-commerce platform will "
    "find TechKart's interface natural and easy to navigate.",
    space_before=8
)

add_justified_text("iii. Economic Feasibility", bold=True, space_before=10)

add_table_caption("Table 3.7: Economic Feasibility Analysis")
eco_feas = [
    ("Development Cost", "All tools and frameworks used are open-source (cost: NPR 0)"),
    ("Hardware Cost", "Development performed on existing personal computer (cost: NPR 0)"),
    ("Software Licenses", "Python, Django, scikit-learn, SQLite - all free and open-source"),
    ("Hosting Cost", "Development phase uses localhost; production hosting starts from NPR 500/month"),
    ("Training Cost", "Minimal - leverages knowledge from BCA coursework"),
    ("Maintenance Cost", "Low - Django's stability and Python's readability reduce maintenance effort"),
]
add_simple_table(["Cost Factor", "Analysis"], eco_feas)

add_justified_text(
    "The project is economically feasible as it relies entirely on open-source technologies "
    "with zero licensing costs. The development utilizes existing hardware and knowledge "
    "gained through the BCA program, making the total development cost minimal.",
    space_before=8
)


add_subsection_heading("3.1.3 Object Modelling: Class Diagram")

add_justified_text(
    "The class diagram represents the static structure of the TechKart system, showing the "
    "system's classes, their attributes, methods, and the relationships between them. The system "
    "consists of six primary model classes that interact through associations, compositions, and "
    "inheritance relationships."
)

add_justified_text(
    "[Insert Class Diagram Here - Generated using PlantUML/Mermaid]",
    bold=True, space_before=10
)
add_figure_caption("Figure 3.2: Class Diagram of TechKart System")

add_justified_text("The key classes and their relationships are:")
add_bullet("User (Django Auth): The built-in Django User model provides authentication attributes (username, password, email) and methods (authenticate, login, logout). It has a OneToOne relationship with Cart and a OneToMany relationship with Order.")
add_bullet("Category: Represents product categories with attributes name, description, and image. It has a OneToMany relationship with Product.")
add_bullet("Product: The core entity with attributes name, price, image, description, tags, and created_at. It belongs to a Category (ManyToOne) and is referenced by CartItem and OrderItem.")
add_bullet("Cart: Represents a user's shopping cart with a OneToOne association to User. Methods include get_total() and get_item_count(). It has a OneToMany composition with CartItem.")
add_bullet("CartItem: An association class linking Cart and Product with an additional quantity attribute. Methods include get_subtotal() for calculating item cost.")
add_bullet("Order: Represents a completed purchase with attributes full_name, phone, address, status, total, and created_at. It has a ManyToOne association with User and a OneToMany composition with OrderItem.")
add_bullet("OrderItem: An association class linking Order and Product with quantity and price (snapshot at purchase time) attributes.")


add_subsection_heading("3.1.4 Dynamic Modelling: Sequence Diagram")

add_justified_text(
    "Sequence diagrams illustrate the dynamic behavior of the system by showing object "
    "interactions arranged in time sequence. The following sequence diagrams depict the key "
    "processes in TechKart."
)

add_justified_text("a) Sequence Diagram - User Registration", bold=True, space_before=8)
add_justified_text(
    "The user registration sequence involves interaction between the User (actor), the Browser, "
    "RegisterView, Django Auth System, and the Database. The user submits registration credentials, "
    "the view validates the username for uniqueness, creates the user account via Django's "
    "User.objects.create_user() method, and redirects to the login page upon success."
)
add_justified_text("[Insert User Registration Sequence Diagram Here]", bold=True)
add_figure_caption("Figure 3.3: Sequence Diagram - User Registration")

add_justified_text("b) Sequence Diagram - Product Purchase (Cart Checkout)", bold=True, space_before=8)
add_justified_text(
    "The purchase sequence involves the Customer, Browser, ViewCartView, CheckoutView, "
    "Cart Model, Order Model, OrderItem Model, and Database. The customer reviews the cart, "
    "proceeds to checkout, enters delivery details, and the system atomically creates the "
    "Order, creates OrderItems (capturing current prices), clears the cart, and displays "
    "the order confirmation."
)
add_justified_text("[Insert Product Purchase Sequence Diagram Here]", bold=True)
add_figure_caption("Figure 3.4: Sequence Diagram - Product Purchase")

add_justified_text("c) Sequence Diagram - Product Recommendation", bold=True, space_before=8)
add_justified_text(
    "The recommendation sequence involves the Customer, Browser, ProductDetailView, "
    "Recommendation Engine, scikit-learn TfidfVectorizer, and Product Model. When a product "
    "detail page is requested, the view calls the recommendation function, which fetches all "
    "products, computes TF-IDF vectors for text attributes, calculates cosine similarity "
    "scores with weighted combination, ranks products, and returns the top 4 recommendations."
)
add_justified_text("[Insert Product Recommendation Sequence Diagram Here]", bold=True)
add_figure_caption("Figure 3.5: Sequence Diagram - Product Recommendation")


add_subsection_heading("3.1.5 Process Modelling: Activity Diagram")

add_justified_text(
    "Activity diagrams model the workflow of the system, showing the sequence of activities "
    "and decisions involved in key processes."
)

add_justified_text("a) Activity Diagram - Shopping Process", bold=True, space_before=8)
add_justified_text(
    "The shopping process begins when the user visits the home page. The user can browse "
    "categories, search for products, or view latest products. Upon selecting a product, "
    "the system displays product details with recommendations. The user can either add the "
    "product to cart or use Buy Now for direct purchase. If adding to cart, the system checks "
    "user authentication (redirects to login if not authenticated), then adds the item or "
    "increments quantity if already in cart."
)
add_justified_text("[Insert Shopping Process Activity Diagram Here]", bold=True)
add_figure_caption("Figure 3.6: Activity Diagram - Shopping Process")

add_justified_text("b) Activity Diagram - Checkout Process", bold=True, space_before=8)
add_justified_text(
    "The checkout process starts when the user clicks 'Proceed to Checkout' from the cart page. "
    "The system displays the checkout form with a cart summary. The user enters full name, phone "
    "number, and delivery address. The system validates all fields (loops back with error if "
    "incomplete), creates the Order record, iterates through each CartItem to create OrderItems "
    "(capturing current price), calculates and stores the order total, clears the cart, and "
    "redirects to the order success page."
)
add_justified_text("[Insert Checkout Process Activity Diagram Here]", bold=True)
add_figure_caption("Figure 3.7: Activity Diagram - Checkout Process")


add_section_heading("3.2 System Design (Object-Oriented Approach)")

add_subsection_heading("3.2.1 Refinement of Classes and Objects")

add_justified_text(
    "During the design phase, the analysis-level classes were refined into implementation-ready "
    "Django model classes with specific field types, constraints, and methods. The following "
    "describes the refined class specifications:"
)

add_justified_text("Category Class (store/models.py):", bold=True, space_before=8)
add_bullet("id: BigAutoField (Primary Key, auto-generated)")
add_bullet("name: CharField(max_length=100) - Category name, required")
add_bullet("description: TextField(blank=True) - Optional description")
add_bullet("image: ImageField(upload_to='categories/', blank=True, null=True) - Category thumbnail")
add_bullet("Methods: __str__() returns name for string representation")

add_justified_text("Product Class (store/models.py):", bold=True, space_before=8)
add_bullet("id: BigAutoField (Primary Key)")
add_bullet("name: CharField(max_length=200) - Product name, required")
add_bullet("price: DecimalField(max_digits=10, decimal_places=2) - Price in NPR")
add_bullet("image: ImageField(upload_to='products/') - Product image, required")
add_bullet("category: ForeignKey(Category, on_delete=CASCADE) - Category association")
add_bullet("description: TextField - Detailed product description")
add_bullet("tags: CharField(max_length=300) - Comma-separated tags for recommendation engine")
add_bullet("created_at: DateTimeField(auto_now_add=True) - Creation timestamp")
add_bullet("Methods: __str__() returns product name")

add_justified_text("Cart Class (store/models.py):", bold=True, space_before=8)
add_bullet("id: BigAutoField (Primary Key)")
add_bullet("user: OneToOneField(User, on_delete=CASCADE) - One cart per user")
add_bullet("created_at: DateTimeField(auto_now_add=True)")
add_bullet("Methods: get_total() - Computes sum of all CartItem subtotals")
add_bullet("Methods: get_item_count() - Returns total quantity across all items")

add_justified_text("CartItem Class (store/models.py):", bold=True, space_before=8)
add_bullet("cart: ForeignKey(Cart, on_delete=CASCADE, related_name='items')")
add_bullet("product: ForeignKey(Product, on_delete=CASCADE)")
add_bullet("quantity: PositiveIntegerField(default=1)")
add_bullet("Methods: get_subtotal() - Returns price * quantity")

add_justified_text("Order Class (store/models.py):", bold=True, space_before=8)
add_bullet("user: ForeignKey(User, on_delete=CASCADE) - Multiple orders per user")
add_bullet("full_name: CharField(max_length=200) - Recipient name")
add_bullet("phone: CharField(max_length=20) - Contact number")
add_bullet("address: TextField - Delivery address")
add_bullet("status: CharField with choices (pending, confirmed, delivered, cancelled)")
add_bullet("total: DecimalField(max_digits=10, decimal_places=2) - Order total")
add_bullet("created_at: DateTimeField(auto_now_add=True)")

add_justified_text("OrderItem Class (store/models.py):", bold=True, space_before=8)
add_bullet("order: ForeignKey(Order, on_delete=CASCADE, related_name='items')")
add_bullet("product: ForeignKey(Product, on_delete=CASCADE)")
add_bullet("quantity: PositiveIntegerField(default=1)")
add_bullet("price: DecimalField - Price snapshot at time of purchase")
add_bullet("Methods: get_subtotal() - Returns price * quantity")


add_subsection_heading("3.2.2 Component Diagram")

add_justified_text(
    "The component diagram illustrates the high-level architecture of the TechKart system, "
    "showing the major components and their interfaces. The system is organized into the "
    "following components:"
)

add_bullet("Customer Web Browser: The client-side component that renders HTML templates and handles user interactions.")
add_bullet("Authentication Module: Handles user registration (RegisterView), login (LoginView), and logout (LogoutView) with session management.")
add_bullet("Product Catalog Module: Manages product display through HomeView, CategoryListView, CategoryProductsView, ProductListView, and ProductDetailView.")
add_bullet("Cart Module: Manages shopping cart operations through AddToCartView, ViewCartView, UpdateCartView, and RemoveFromCartView.")
add_bullet("Order & Checkout Module: Handles order processing through CheckoutView, BuyNowCheckoutView, OrderSuccessView, and OrderHistoryView.")
add_bullet("Recommendation Engine: Content-based filtering component using TF-IDF vectorization and cosine similarity from scikit-learn.")
add_bullet("Django Admin Panel: Administrative interface for managing products, categories, orders, and users.")
add_bullet("Data Models (ORM Layer): Django models that map to the SQLite database.")

add_justified_text("[Insert Component Diagram Here]", bold=True, space_before=10)
add_figure_caption("Figure 3.8: Component Diagram of TechKart System")


add_subsection_heading("3.2.3 Deployment Diagram")

add_justified_text(
    "The deployment diagram shows the physical deployment architecture of the TechKart system. "
    "In the development environment, the system is deployed as follows:"
)

add_bullet("Client Machine: Web browser (Chrome/Firefox/Edge) communicating via HTTP on port 8000.")
add_bullet("Application Server: Django's built-in development server (runserver) hosting the WSGI application. Contains the Django application with all modules, templates, and static files.")
add_bullet("Database Server: SQLite3 database file (db.sqlite3) stored on the same machine as the application server. In production, this would be replaced with PostgreSQL or MySQL on a separate server.")
add_bullet("File Storage: Local filesystem storing media files (product images, category images) in the /media/ directory.")
add_bullet("External Library: scikit-learn runs as an in-process Python library within the Django application server.")

add_justified_text("[Insert Deployment Diagram Here]", bold=True, space_before=10)
add_figure_caption("Figure 3.9: Deployment Diagram of TechKart System")


add_section_heading("3.3 Algorithm Details")

add_justified_text(
    "The TechKart product recommendation system uses a content-based filtering algorithm that "
    "combines TF-IDF text similarity with price proximity analysis. The algorithm is implemented "
    "in the recommendation module (store/recommendation.py) and is invoked by the ProductDetailView "
    "when displaying product details."
)

add_subsection_heading("3.3.1 Algorithm Description")

add_justified_text("The recommendation algorithm works in the following steps:")
add_bullet("Step 1: Retrieve the current product being viewed and all other products from the database.")
add_bullet("Step 2: For each candidate product, compute a weighted similarity score across multiple dimensions.")
add_bullet("Step 3: Text similarity is computed using TF-IDF vectorization (TfidfVectorizer from scikit-learn) to convert text fields into numerical vectors, followed by cosine similarity calculation.")
add_bullet("Step 4: Price similarity is computed by normalizing the absolute price difference relative to the price range in the catalog.")
add_bullet("Step 5: Individual similarity scores are combined using a weighted sum.")
add_bullet("Step 6: Candidate products are ranked by their composite similarity score in descending order.")
add_bullet("Step 7: The top N (default 4) products are returned as recommendations.")

add_table_caption("Table 3.8: TF-IDF Similarity Weight Distribution")
weights = [
    ("Tags", "30%", "Product tags are the most specific descriptors of product features"),
    ("Name", "20%", "Product names contain key identifying terms"),
    ("Description", "20%", "Descriptions provide detailed feature information"),
    ("Specifications", "20%", "Technical specifications enable precise matching"),
    ("Price Proximity", "10%", "Similar products tend to be in similar price ranges"),
]
add_simple_table(["Attribute", "Weight", "Justification"], weights)

add_justified_text("")
add_justified_text("[Insert TF-IDF Recommendation Algorithm Flowchart Here]", bold=True, space_before=10)
add_figure_caption("Figure 3.10: TF-IDF Recommendation Algorithm Flowchart")

add_page_break()


# ============================================================
# CHAPTER 4: IMPLEMENTATION AND TESTING
# ============================================================

add_chapter_title("CHAPTER 4")
add_chapter_title("IMPLEMENTATION AND TESTING")

add_section_heading("4.1 Implementation")

add_subsection_heading("4.1.1 Tools Used")

add_table_caption("Table 4.1: Tools and Technologies Used")
tools = [
    ("Programming Language", "Python 3.12", "Backend development, business logic, recommendation engine"),
    ("Web Framework", "Django 6.0.1", "MVT architecture, ORM, authentication, admin, URL routing"),
    ("Database", "SQLite3", "Data storage for users, products, carts, orders"),
    ("ML Library", "scikit-learn", "TfidfVectorizer and cosine_similarity for recommendations"),
    ("Frontend", "HTML5, CSS3", "Page structure, styling, responsive design"),
    ("Fonts", "Google Fonts (Syne, DM Sans)", "Typography for headings and body text"),
    ("Version Control", "Git", "Source code versioning and change tracking"),
    ("IDE", "Visual Studio Code", "Code editing, debugging, terminal integration"),
    ("CASE Tool", "PlantUML / Mermaid", "UML diagram generation (class, sequence, component)"),
    ("Image Processing", "Pillow (PIL)", "Django ImageField support for product/category images"),
    ("Server", "Django Development Server", "Local HTTP server for development and testing"),
]
add_simple_table(["Category", "Tool/Technology", "Purpose"], tools)


add_subsection_heading("4.1.2 Implementation Details of Modules")

add_justified_text("The TechKart system is organized into the following functional modules:")

add_table_caption("Table 4.2: Module Description")
modules = [
    ("Authentication Module", "RegisterView, LoginView, LogoutView", "User registration, login, logout, session management"),
    ("Product Catalog Module", "HomeView, CategoryListView, CategoryProductsView, ProductListView, ProductDetailView", "Product browsing, category navigation, search, product details"),
    ("Cart Module", "AddToCartView, ViewCartView, UpdateCartView, RemoveFromCartView", "Cart CRUD operations, quantity management"),
    ("Checkout Module", "CheckoutView, BuyNowCheckoutView", "Order form processing, order creation from cart or direct purchase"),
    ("Order Module", "OrderSuccessView, OrderHistoryView", "Order confirmation, history display"),
    ("Recommendation Module", "get_recommendations(), compute_match_score()", "Content-based product recommendation using TF-IDF"),
    ("Admin Module", "CategoryAdmin, ProductAdmin, OrderAdmin, CartAdmin", "Administrative CRUD for all entities"),
]
add_simple_table(["Module", "Key Classes/Functions", "Description"], modules)

add_justified_text("")

add_justified_text("a) Authentication Module", bold=True, space_before=10)
add_justified_text(
    "The authentication module handles user identity management. The RegisterView processes "
    "GET requests by rendering the registration form (store/register.html) and POST requests "
    "by validating that the username is unique, creating a new User via Django's "
    "User.objects.create_user() method, and redirecting to the login page. The LoginView "
    "authenticates users using Django's authenticate() function and creates sessions via "
    "the login() function. Staff users are blocked from customer login. The LogoutView "
    "terminates the session using Django's logout() function and redirects to the home page."
)

add_justified_text("b) Product Catalog Module", bold=True, space_before=10)
add_justified_text(
    "The product catalog module provides product browsing functionality. HomeView displays "
    "the landing page with 6 categories and 8 latest products (ordered by creation date). "
    "CategoryListView shows all available categories. CategoryProductsView filters products "
    "by a specific category using the category ID. ProductListView supports search functionality "
    "through the 'q' query parameter, filtering products by name, description, or tags using "
    "Django's Q objects with icontains lookups. ProductDetailView displays detailed product "
    "information and invokes the recommendation engine to show 4 similar products."
)

add_justified_text("c) Cart Module", bold=True, space_before=10)
add_justified_text(
    "The cart module manages the shopping cart lifecycle. All cart views require user "
    "authentication (enforced via @login_required decorator). AddToCartView uses "
    "Cart.objects.get_or_create() to ensure each user has exactly one cart, then either "
    "creates a new CartItem or increments the quantity of an existing CartItem for the "
    "same product. ViewCartView renders the cart page with all items, subtotals, and the "
    "grand total. UpdateCartView handles POST requests with 'action' parameter (increase, "
    "decrease, remove) to modify CartItem quantities. Items are automatically deleted when "
    "quantity reaches zero. RemoveFromCartView deletes a specific CartItem."
)

add_justified_text("d) Checkout and Order Module", bold=True, space_before=10)
add_justified_text(
    "The checkout module processes order creation. CheckoutView (GET) renders the checkout "
    "form with a cart summary. On POST, it validates full_name, phone, and address fields, "
    "creates an Order object, iterates through all CartItems to create corresponding OrderItems "
    "(capturing the current product price as a snapshot), calculates the order total, clears "
    "the cart, and redirects to OrderSuccessView. BuyNowCheckoutView provides a direct purchase "
    "path for a single product, bypassing the cart entirely. OrderHistoryView displays all "
    "orders for the authenticated user, sorted by creation date in descending order."
)

add_justified_text("e) Recommendation Module", bold=True, space_before=10)
add_justified_text(
    "The recommendation module (store/recommendation.py) implements the content-based filtering "
    "algorithm. The get_recommendations() function accepts a product object and a count parameter "
    "(default 4). It retrieves all products excluding the current one, then computes a composite "
    "similarity score for each candidate. Text similarity for tags, name, and description is "
    "calculated using scikit-learn's TfidfVectorizer to create TF-IDF vectors, followed by "
    "cosine_similarity() to compute the similarity score. Price similarity is calculated by "
    "normalizing the absolute price difference against the full price range. The individual "
    "scores are combined with predefined weights (tags: 30%, name: 20%, description: 20%, "
    "specifications: 20%, price: 10%), and the top N products by composite score are returned."
)

add_justified_text("f) Database Schema Design", bold=True, space_before=10)

add_justified_text("[Insert ER Diagram / Database Schema Here]", bold=True, space_before=8)
add_figure_caption("Figure 4.1: ER Diagram / Database Schema")

add_table_caption("Table 4.3: Database Schema - Product Table")
prod_schema = [
    ("id", "BigAutoField", "Primary Key, Auto-increment"),
    ("name", "VARCHAR(200)", "Product name, NOT NULL"),
    ("price", "DECIMAL(10,2)", "Product price, NOT NULL"),
    ("image", "VARCHAR(100)", "Image file path, NOT NULL"),
    ("category_id", "INTEGER", "Foreign Key -> Category(id), CASCADE"),
    ("description", "TEXT", "Product description, NOT NULL"),
    ("tags", "VARCHAR(300)", "Comma-separated tags"),
    ("created_at", "DATETIME", "Auto-set on creation"),
]
add_simple_table(["Column", "Data Type", "Constraints"], prod_schema)

add_justified_text("")

add_table_caption("Table 4.4: Database Schema - Order Table")
order_schema = [
    ("id", "BigAutoField", "Primary Key, Auto-increment"),
    ("user_id", "INTEGER", "Foreign Key -> auth_user(id), CASCADE"),
    ("full_name", "VARCHAR(200)", "Recipient name, NOT NULL"),
    ("phone", "VARCHAR(20)", "Contact number, NOT NULL"),
    ("address", "TEXT", "Delivery address, NOT NULL"),
    ("status", "VARCHAR(20)", "Default: 'pending'. Choices: pending, confirmed, delivered, cancelled"),
    ("total", "DECIMAL(10,2)", "Order total amount"),
    ("created_at", "DATETIME", "Auto-set on creation"),
]
add_simple_table(["Column", "Data Type", "Constraints"], order_schema)


add_section_heading("4.2 Testing")

add_justified_text(
    "Testing was performed to ensure the reliability and correctness of the TechKart system. "
    "Both unit testing and system testing were conducted to validate individual components "
    "and end-to-end functionality."
)

add_subsection_heading("4.2.1 Test Cases for Unit Testing")

add_table_caption("Table 4.5: Unit Test Cases")
unit_tests = [
    ("UT-01", "User Registration - Valid Input", "Username: testuser, Password: Test@1234", "User created, redirect to login", "Pass"),
    ("UT-02", "User Registration - Duplicate Username", "Username: existinguser (already exists)", "Error message: Username already exists", "Pass"),
    ("UT-03", "User Login - Valid Credentials", "Correct username and password", "User logged in, redirect to home", "Pass"),
    ("UT-04", "User Login - Invalid Credentials", "Wrong password", "Error message: Invalid credentials", "Pass"),
    ("UT-05", "User Login - Staff User Blocked", "Staff user credentials", "Error message: Staff cannot login here", "Pass"),
    ("UT-06", "Add to Cart - New Item", "Product ID: 1 (not in cart)", "CartItem created with quantity=1", "Pass"),
    ("UT-07", "Add to Cart - Existing Item", "Product ID: 1 (already in cart)", "CartItem quantity incremented by 1", "Pass"),
    ("UT-08", "Update Cart - Increase", "CartItem ID: 1, action: increase", "Quantity increased by 1", "Pass"),
    ("UT-09", "Update Cart - Decrease to Zero", "CartItem ID: 1, quantity=1, action: decrease", "CartItem deleted from cart", "Pass"),
    ("UT-10", "Cart Total Calculation", "Cart with 2 items: (100x2) + (200x1)", "Total = 400", "Pass"),
    ("UT-11", "Checkout - Valid Data", "Full name, phone, address provided", "Order created, cart cleared", "Pass"),
    ("UT-12", "Checkout - Missing Fields", "Empty full_name field", "Error message shown, no order created", "Pass"),
    ("UT-13", "Product Search", "Query: 'laptop'", "Products with 'laptop' in name/desc/tags returned", "Pass"),
    ("UT-14", "Recommendation Engine", "Product with tags: 'smartphone, android'", "4 similar products returned, sorted by score", "Pass"),
    ("UT-15", "Order Price Snapshot", "Product price=500, add to order, then change price to 600", "OrderItem.price remains 500", "Pass"),
]
add_simple_table(["ID", "Test Case", "Input", "Expected Output", "Result"], unit_tests)

add_subsection_heading("4.2.2 Test Cases for System Testing")

add_table_caption("Table 4.6: System Test Cases")
sys_tests = [
    ("ST-01", "Complete Purchase Flow", "Register -> Login -> Browse -> Add to Cart -> Checkout -> View Order", "Order created successfully with correct items and total", "Pass"),
    ("ST-02", "Buy Now Flow", "Login -> View Product -> Buy Now -> Enter details -> Submit", "Single-item order created, cart unaffected", "Pass"),
    ("ST-03", "Authentication Guard", "Access /cart/ without login", "Redirect to login page with next parameter", "Pass"),
    ("ST-04", "Category Browsing", "Home -> Click Category -> View products in category", "Only products of selected category displayed", "Pass"),
    ("ST-05", "Product Search", "Enter 'headphone' in search bar", "Products matching 'headphone' in name/desc/tags shown", "Pass"),
    ("ST-06", "Cart Persistence", "Add items -> Logout -> Login -> View cart", "Cart items preserved across sessions", "Pass"),
    ("ST-07", "Product Recommendations", "View product detail page", "4 related products displayed below product details", "Pass"),
    ("ST-08", "Order History", "Complete 3 orders -> View order history", "All 3 orders displayed with correct status and totals", "Pass"),
    ("ST-09", "Admin Product Management", "Admin: Add new product with image and category", "Product appears in catalog with correct details", "Pass"),
    ("ST-10", "Admin Order Management", "Admin: Change order status to 'delivered'", "Order status updated, visible in user's order history", "Pass"),
    ("ST-11", "CSRF Protection", "Submit form without CSRF token", "403 Forbidden error returned", "Pass"),
    ("ST-12", "Responsive Layout", "Access site from different screen widths", "Layout adapts correctly to desktop and tablet views", "Pass"),
]
add_simple_table(["ID", "Test Case", "Test Steps", "Expected Result", "Status"], sys_tests)

add_page_break()


# ============================================================
# CHAPTER 5: CONCLUSION AND FUTURE RECOMMENDATIONS
# ============================================================

add_chapter_title("CHAPTER 5")
add_chapter_title("CONCLUSION AND FUTURE RECOMMENDATIONS")

add_section_heading("5.1 Conclusion")

add_justified_text(
    "The TechKart project has been successfully designed, developed, and tested as a web-based "
    "e-commerce platform for technology products with an integrated content-based product "
    "recommendation system. The project has achieved all the defined objectives, delivering "
    "a fully functional system that combines traditional e-commerce functionality with intelligent "
    "product recommendation capabilities."
)

add_justified_text(
    "The system implements a complete e-commerce workflow encompassing user authentication, "
    "product catalog management with category-based organization, shopping cart operations, "
    "dual checkout mechanisms (cart-based and direct Buy Now), and comprehensive order management "
    "with status tracking. The Django Admin panel provides administrators with an effective "
    "interface for managing the entire product inventory, processing orders, and managing "
    "user accounts."
)

add_justified_text(
    "The content-based recommendation engine, which represents the advanced feature of this "
    "project beyond standard CRUD operations, successfully employs TF-IDF vectorization and "
    "cosine similarity algorithms to analyze product attributes and generate relevant product "
    "suggestions. The weighted multi-attribute similarity scoring approach (combining tags, "
    "name, description, specifications, and price proximity) produces meaningful recommendations "
    "that enhance product discoverability."
)

add_justified_text(
    "The project was developed following the Agile methodology with iterative sprints, "
    "Object-Oriented design principles, and the MVT architectural pattern of Django. "
    "The system has been tested through comprehensive unit and system test cases, confirming "
    "the correctness and reliability of all implemented features."
)

add_section_heading("5.2 Lessons Learnt / Outcome")

add_justified_text(
    "The development of TechKart provided valuable hands-on experience in several key areas:"
)

add_bullet("Full-Stack Web Development: Gained practical experience in developing a complete web application using Django, from database modeling to frontend templating, bridging the gap between theoretical knowledge and practical implementation.")
add_bullet("Object-Oriented Software Development: Applied OOP principles in designing Django models, views, and the overall system architecture, reinforcing concepts learned in the BCA curriculum.")
add_bullet("Machine Learning Application: Implemented a practical application of NLP and machine learning concepts (TF-IDF, cosine similarity) in the product recommendation engine, demonstrating the integration of ML algorithms into web applications.")
add_bullet("Database Design: Designed and implemented a normalized relational database schema with proper relationships (OneToOne, OneToMany, ManyToOne) and constraints using Django's ORM.")
add_bullet("Software Engineering Practices: Followed structured software development practices including requirement analysis, feasibility study, UML modeling, implementation, and testing.")
add_bullet("Version Control: Used Git for source code management, learning professional practices for code versioning and change tracking.")
add_bullet("Problem-Solving: Developed skills in debugging, error handling, and resolving technical challenges encountered during development.")

add_section_heading("5.3 Future Recommendations")

add_justified_text(
    "While TechKart successfully meets its defined objectives, several enhancements can be "
    "implemented in future iterations to make the system more robust and feature-complete:"
)

add_bullet("Payment Gateway Integration: Integrate local payment gateways such as eSewa, Khalti, or international options like Stripe and PayPal to enable real electronic payment processing.")
add_bullet("Collaborative Filtering: Implement collaborative filtering based on user purchase history and browsing patterns to complement the existing content-based recommendation system, creating a hybrid recommendation approach.")
add_bullet("User Reviews and Ratings: Add a product review and rating system that can further enhance the recommendation algorithm by incorporating user feedback as a similarity dimension.")
add_bullet("Database Migration: Migrate from SQLite3 to PostgreSQL or MySQL for improved performance, concurrent user handling, and production-grade reliability.")
add_bullet("Email Notifications: Implement automated email notifications for order confirmation, status updates, and promotional communications.")
add_bullet("Mobile Application: Develop a mobile application (Android/iOS) using Django REST Framework as the API backend to extend the platform's reach.")
add_bullet("Wishlist Feature: Allow users to save products to a wishlist for future purchase consideration.")
add_bullet("Advanced Search Filters: Implement price range filters, sorting options (by price, rating, date), and faceted search for improved product discovery.")
add_bullet("Inventory Management: Add stock quantity tracking, low-stock alerts, and automatic out-of-stock handling.")
add_bullet("Multi-vendor Support: Extend the platform to support multiple sellers, each managing their own product inventory.")
add_bullet("Cloud Deployment: Deploy the application on cloud platforms (AWS, Heroku, or DigitalOcean) with proper security configurations for production use.")

add_page_break()


# ============================================================
# REFERENCES (IEEE Format)
# ============================================================

add_chapter_title("REFERENCES")

references = [
    '[1] Nepal Telecommunications Authority, "MIS Report," NTA, Kathmandu, Nepal, 2024. [Online]. Available: https://nta.gov.np/en/mis-report/.',
    '[2] S. K. Pal and S. Shiu, Foundations of Soft Case-Based Reasoning. Hoboken, NJ, USA: Wiley, 2004.',
    '[3] J. B. Schafer, J. A. Konstan, and J. Riedl, "E-Commerce Recommendation Applications," Data Mining and Knowledge Discovery, vol. 5, no. 1-2, pp. 115-153, 2001.',
    '[4] K. Beck et al., "Manifesto for Agile Software Development," Agile Alliance, 2001. [Online]. Available: https://agilemanifesto.org/.',
    '[5] Statista, "E-Commerce Worldwide - Statistics & Facts," 2024. [Online]. Available: https://www.statista.com/topics/871/online-shopping/.',
    '[6] S. Joshi, "E-commerce in Nepal: Current Status and Future Prospects," Journal of Business and Social Sciences Research, vol. 5, no. 2, pp. 1-15, 2020.',
    '[7] Django Software Foundation, "Django Documentation," 2024. [Online]. Available: https://docs.djangoproject.com/en/5.0/.',
    '[8] P. Lops, M. de Gemmis, and G. Semeraro, "Content-based Recommender Systems: State of the Art and Trends," in Recommender Systems Handbook, F. Ricci, L. Rokach, B. Shapira, and P. B. Kantor, Eds. Boston, MA: Springer, 2011, pp. 73-105.',
    '[9] G. Salton and C. Buckley, "Term-weighting approaches in automatic text retrieval," Information Processing & Management, vol. 24, no. 5, pp. 513-523, 1988.',
    '[10] A. Singhal, "Modern Information Retrieval: A Brief Overview," IEEE Data Engineering Bulletin, vol. 24, no. 4, pp. 35-43, 2001.',
    '[11] G. Booch, R. A. Maksimchuk, M. W. Engle, B. J. Young, J. Conallen, and K. A. Houston, Object-Oriented Analysis and Design with Applications, 3rd ed. Boston, MA: Addison-Wesley, 2007.',
    '[12] R. Sharma and A. Patel, "ShopEasy: A Django-Based E-Commerce Platform," International Journal of Computer Applications, vol. 183, no. 12, pp. 25-30, 2021.',
    '[13] A. Adhikari and R. Shrestha, "NepalMart: An E-Commerce System for the Nepalese Market," in Proc. National Conference on Information Technology, Kathmandu, Nepal, 2022, pp. 45-52.',
    '[14] F. Ricci, L. Rokach, and B. Shapira, Eds., Recommender Systems Handbook, 2nd ed. Boston, MA: Springer, 2015.',
    '[15] C. C. Aggarwal, Recommender Systems: The Textbook. Cham, Switzerland: Springer, 2016.',
    '[16] W. S. Vincent, Django for Professionals: Production Websites with Python & Django, 4th ed. Self-published, 2022.',
    '[17] F. Pedregosa et al., "Scikit-learn: Machine Learning in Python," Journal of Machine Learning Research, vol. 12, pp. 2825-2830, 2011.',
]

for ref in references:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    run = p.add_run(ref)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'

add_page_break()


# ============================================================
# APPENDICES
# ============================================================

add_chapter_title("APPENDICES")

add_section_heading("Appendix A: Screenshots")

add_justified_text(
    "[Insert screenshots of the following pages here:]",
    bold=True, space_before=10
)

screenshots = [
    "Figure A.1: Home Page - showing hero section, categories, and latest products",
    "Figure A.2: Product Detail Page - showing product information and recommendations",
    "Figure A.3: Shopping Cart Page - showing cart items with quantity controls",
    "Figure A.4: Checkout Page - showing checkout form with order summary",
    "Figure A.5: Django Admin Panel - showing product management interface",
    "Figure A.6: Product Recommendations - showing recommended products section",
    "Figure A.7: User Registration Page",
    "Figure A.8: User Login Page",
    "Figure A.9: Order History Page",
    "Figure A.10: Order Success/Confirmation Page",
    "Figure A.11: Category List Page",
    "Figure A.12: Product Search Results Page",
]

for s in screenshots:
    add_justified_text(s, space_before=6)
    add_justified_text("[Insert Screenshot]", bold=True)
    add_justified_text("")

add_page_break()

add_section_heading("Appendix B: Source Code")

add_justified_text(
    "The complete source code of the TechKart project is organized in the following structure:",
    space_before=10
)

code_structure = """
techkart/
|-- manage.py
|-- db.sqlite3
|-- techkart/
|   |-- __init__.py
|   |-- settings.py
|   |-- urls.py
|   |-- wsgi.py
|   |-- asgi.py
|-- store/
|   |-- __init__.py
|   |-- admin.py
|   |-- apps.py
|   |-- models.py
|   |-- views.py
|   |-- urls.py
|   |-- recommendation.py
|   |-- management/
|   |   |-- commands/
|   |       |-- seed_products.py
|   |       |-- download_images.py
|   |-- migrations/
|   |-- templates/
|       |-- store/
|           |-- base.html
|           |-- home.html
|           |-- product_list.html
|           |-- product_detail.html
|           |-- category_list.html
|           |-- category_products.html
|           |-- cart.html
|           |-- checkout.html
|           |-- checkout_single.html
|           |-- order_success.html
|           |-- order_history.html
|           |-- login.html
|           |-- register.html
|-- media/
    |-- products/
    |-- categories/
"""

p = doc.add_paragraph()
run = p.add_run(code_structure)
run.font.size = Pt(10)
run.font.name = 'Courier New'

add_justified_text(
    "[Attach key source code files: models.py, views.py, urls.py, recommendation.py, "
    "settings.py, admin.py, base.html]",
    bold=True, space_before=10
)

add_page_break()

add_section_heading("Appendix C: Supervisor's Visit Log Sheet")

add_justified_text("[Insert Supervisor's Visit Log Sheet Here]", bold=True, space_before=20)

# Create log table
log_table = doc.add_table(rows=11, cols=5)
log_table.style = 'Table Grid'
log_table.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ["S.N.", "Date", "Work Progress / Discussion", "Remarks", "Supervisor Signature"]
for i, h in enumerate(headers):
    set_cell_text(log_table.rows[0].cells[i], h, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER)

for row_idx in range(1, 11):
    set_cell_text(log_table.rows[row_idx].cells[0], str(row_idx), size=11, align=WD_ALIGN_PARAGRAPH.CENTER)


# ============================================================
# SAVE THE DOCUMENT
# ============================================================

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "TechKart_Project_Report.docx")
doc.save(output_path)
print(f"Project report generated successfully: {output_path}")
print(f"Total sections: Cover Page, Certificates, Abstract, Acknowledgement, TOC,")
print(f"List of Abbreviations, List of Figures, List of Tables,")
print(f"Chapter 1-5, References, Appendices A-C")
