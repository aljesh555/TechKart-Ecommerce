"""
TechKart BCA Project-II (CAPJ356) Presentation Generator
Tribhuvan University - BCA Final Year
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Colors
BLUE = RGBColor(13, 110, 253)
DARK_BLUE = RGBColor(15, 23, 42)
WHITE = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(244, 247, 251)
TEXT_COLOR = RGBColor(26, 26, 46)
TEXT_MUTED = RGBColor(107, 114, 128)
GREEN = RGBColor(25, 135, 84)
ACCENT = RGBColor(110, 168, 254)


def add_footer(slide, text="TechKart - BCA Project-II (CAPJ356) | Tribhuvan University"):
    """Add a subtle footer to the slide."""
    left = Inches(0.5)
    top = Inches(6.8)
    width = Inches(9)
    height = Inches(0.3)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(8)
    p.font.color.rgb = TEXT_MUTED
    p.alignment = PP_ALIGN.CENTER


def add_blue_bar(slide):
    """Add a thin blue accent bar at the top."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(0.08)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()


def add_slide_number(slide, num, total=12):
    """Add slide number."""
    left = Inches(9.0)
    top = Inches(6.8)
    width = Inches(0.8)
    height = Inches(0.3)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = f"{num}/{total}"
    p.font.size = Pt(9)
    p.font.color.rgb = TEXT_MUTED
    p.alignment = PP_ALIGN.RIGHT


def add_title_and_bullets(slide, title, bullets, notes_text="", slide_num=1):
    """Standard slide with title and bullet points."""
    add_blue_bar(slide)

    # Title
    left = Inches(0.7)
    top = Inches(0.4)
    width = Inches(8.6)
    height = Inches(0.8)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    # Blue underline accent
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.25), Inches(1.2), Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    # Bullet points
    left = Inches(0.7)
    top = Inches(1.6)
    width = Inches(8.6)
    height = Inches(4.8)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        # Support sub-bullets (indented items starting with "  -")
        if bullet.startswith("  - "):
            p.text = bullet.strip("  - ")
            p.font.size = Pt(14)
            p.font.color.rgb = TEXT_MUTED
            p.level = 1
            p.space_before = Pt(4)
            p.space_after = Pt(4)
        else:
            p.text = bullet
            p.font.size = Pt(16)
            p.font.color.rgb = TEXT_COLOR
            p.space_before = Pt(6)
            p.space_after = Pt(6)

        # Add bullet character
        pPr = p._pPr
        if pPr is None:
            from pptx.oxml.ns import qn
            pPr = p._p.get_or_add_pPr()

    add_footer(slide)
    add_slide_number(slide, slide_num)

    if notes_text:
        slide.notes_slide.notes_text_frame.text = notes_text


def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Use blank layout
    blank_layout = prs.slide_layouts[6]

    # ================================================================
    # SLIDE 1: Title Slide
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)

    # Blue background rectangle
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5)
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BLUE
    bg.line.fill.background()

    # Accent line
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(3.5), Inches(1.8), Inches(3), Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    # University name
    txBox = slide.shapes.add_textbox(Inches(1), Inches(0.8), Inches(8), Inches(0.6))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TRIBHUVAN UNIVERSITY"
    p.font.size = Pt(14)
    p.font.color.rgb = ACCENT
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "Faculty of Humanities and Social Sciences"
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "BCA Programme | Project-II (CAPJ356)"
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.alignment = PP_ALIGN.CENTER

    # Project Title
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.2), Inches(8), Inches(1.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TechKart"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "An E-Commerce Website with\nProduct Recommendation System"
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.alignment = PP_ALIGN.CENTER

    # Accent line below title
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(3.5), Inches(4.2), Inches(3), Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    # Tech stack
    txBox = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(0.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Python  |  Django  |  HTML/CSS  |  SQLite  |  scikit-learn"
    p.font.size = Pt(12)
    p.font.color.rgb = ACCENT
    p.alignment = PP_ALIGN.CENTER

    # Student details
    txBox = slide.shapes.add_textbox(Inches(1), Inches(5.3), Inches(8), Inches(1.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Submitted By:"
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "[Student Name]  |  [Roll No.]  |  BCA 8th Semester"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = ""
    p.font.size = Pt(6)
    p = tf.add_paragraph()
    p.text = "Supervised By:  [Supervisor Name]"
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "[College Name], [Location]"
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.alignment = PP_ALIGN.CENTER

    add_slide_number(slide, 1)

    slide.notes_slide.notes_text_frame.text = (
        "SPEAKER NOTES - Title Slide:\n\n"
        "Good morning respected examiners and faculty members.\n"
        "My name is [Your Name], Roll No [Your Roll No], BCA 8th semester from [College Name].\n"
        "Today I am presenting my final year Project-II titled 'TechKart - An E-Commerce Website "
        "with Product Recommendation System'.\n"
        "This project was developed under the supervision of [Supervisor Name].\n"
        "The system is built using Python Django framework with SQLite database "
        "and uses scikit-learn for the recommendation engine."
    )

    # ================================================================
    # SLIDE 2: Abstract
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Abstract", [
        "TechKart is a full-stack e-commerce web application for electronic products",
        "Built using Django (Python) following Model-View-Template (MVT) architecture",
        "Features a content-based Product Recommendation System using TF-IDF and Cosine Similarity",
        "Users can browse, search, add to cart, and place orders for products",
        "Admin panel allows product, category, and order management",
        "Database: SQLite | Frontend: HTML/CSS (responsive design)",
        "Recommendation engine analyzes product tags, name, description, and price to suggest similar items",
        "Targets the growing need for personalized online shopping in Nepal's e-commerce market",
    ], notes_text=(
        "SPEAKER NOTES - Abstract:\n\n"
        "TechKart is a full-stack e-commerce web application that I built for electronic products like "
        "smartphones, laptops, headphones, smartwatches, and accessories.\n\n"
        "It is developed using Python's Django framework following the MVT - that is Model View Template - architecture.\n\n"
        "The key highlight of this project is the content-based Product Recommendation System. "
        "It uses TF-IDF vectorization and Cosine Similarity to analyze product attributes like tags, name, "
        "description, and price, and then suggests similar products to the user.\n\n"
        "The system supports full shopping workflow - browsing products, searching, cart management, "
        "checkout, and order tracking. The admin can manage everything through Django's admin panel.\n\n"
        "I used SQLite as the database and the frontend is built with responsive HTML/CSS."
    ), slide_num=2)

    # ================================================================
    # SLIDE 3: Introduction
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Introduction", [
        "E-commerce is transforming how people shop globally and in Nepal",
        "Consumers expect personalized product suggestions based on their interests",
        "TechKart addresses this need with an integrated recommendation system",
        "Project focuses on electronics: smartphones, laptops, headphones, smartwatches, accessories",
        "Built as a complete shopping platform (not just a catalog)",
        "Users can register, login, browse, search, add to cart, checkout, and track orders",
        "Content-based filtering recommends products without needing user purchase history",
        "Developed following TU BCA Project-II (CAPJ356) guidelines and academic standards",
    ], notes_text=(
        "SPEAKER NOTES - Introduction:\n\n"
        "E-commerce is growing rapidly in Nepal and worldwide. Consumers now expect not just "
        "an online catalog but a smart shopping experience with personalized recommendations.\n\n"
        "TechKart is designed to provide this experience for electronics products. "
        "It has 5 categories - Smartphones, Laptops, Headphones, Smart Watches, and Accessories.\n\n"
        "What makes this project different from a basic e-commerce site is the recommendation system. "
        "It uses content-based filtering, which means it analyzes the product's own attributes "
        "to find similar items. This is beneficial because it works even for new users "
        "who don't have any purchase history - solving the cold start problem.\n\n"
        "The project covers the complete shopping workflow from registration to order tracking."
    ), slide_num=3)

    # ================================================================
    # SLIDE 4: Problem Statement
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Problem Statement", [
        "Most Nepali e-commerce sites lack smart product recommendation",
        "Users face difficulty finding relevant products among large catalogs",
        "No personalized suggestions = longer browsing time, lower satisfaction",
        "Existing platforms show random or manually curated 'related products'",
        "Small businesses lack affordable tools with built-in recommendation engines",
        "Need for a lightweight, academic-grade system that demonstrates:",
        "  - Content-based filtering using NLP techniques (TF-IDF)",
        "  - Complete e-commerce workflow with Django MVT architecture",
        "  - Product similarity scoring for automated recommendations",
    ], notes_text=(
        "SPEAKER NOTES - Problem Statement:\n\n"
        "The core problem is that most e-commerce platforms in Nepal do not have intelligent "
        "product recommendation systems. When a user is viewing a smartphone, the site might show "
        "completely random products instead of similar phones or accessories.\n\n"
        "This leads to poor user experience - customers spend more time searching and may not "
        "find products they actually want. This is a missed opportunity for cross-selling.\n\n"
        "Existing solutions either use simple manual curation or require expensive enterprise tools. "
        "There is a need for a lightweight, affordable system that can demonstrate content-based "
        "filtering using NLP techniques like TF-IDF.\n\n"
        "Our project addresses this by building an automated recommendation engine that analyzes "
        "product tags, name, description, and price to compute a similarity score."
    ), slide_num=4)

    # ================================================================
    # SLIDE 5: Objectives
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Objectives", [
        "To develop a fully functional e-commerce web application using Django",
        "To implement user authentication (registration, login, logout)",
        "To build product catalog with categories, search, and filtering",
        "To implement shopping cart with add, update, and remove functionality",
        "To develop checkout and order management system",
        "To implement a content-based Product Recommendation System using:",
        "  - TF-IDF (Term Frequency - Inverse Document Frequency) vectorization",
        "  - Cosine Similarity for measuring product relatedness",
        "To provide an admin dashboard for managing products, categories, and orders",
        "To create a responsive, user-friendly frontend interface",
    ], notes_text=(
        "SPEAKER NOTES - Objectives:\n\n"
        "The project has 8 clear objectives.\n\n"
        "First, to develop a complete e-commerce application using Django framework.\n"
        "Second, user authentication - users can register, login, and logout securely.\n"
        "Third, a product catalog organized by categories with search functionality.\n"
        "Fourth, a shopping cart where users can add items, change quantities, or remove items.\n"
        "Fifth, a checkout system that creates orders with delivery details.\n\n"
        "The sixth and most important objective is the recommendation system. "
        "It uses TF-IDF vectorization to convert product text into numerical vectors, "
        "then Cosine Similarity to find how similar two products are. "
        "The system considers tags with 30% weight, name with 20%, description with 20%, "
        "specifications with 20%, and price proximity with 10%.\n\n"
        "Seventh, an admin panel for managing the store. And eighth, a clean responsive UI."
    ), slide_num=5)

    # ================================================================
    # SLIDE 6: Scope and Limitations
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Scope and Limitations", [
        "SCOPE:",
        "  - Complete e-commerce with 5 categories and 20+ seeded products",
        "  - User registration, login/logout, session management",
        "  - Product browsing, keyword search (name, description, tags)",
        "  - Cart operations: add, increase, decrease, remove items",
        "  - Checkout (cart-based + direct Buy Now), order history",
        "  - Content-based recommendation on product detail page",
        "  - Django admin panel for store management",
        "",
        "LIMITATIONS:",
        "  - No real payment gateway integration (Cash on Delivery only)",
        "  - No collaborative filtering (requires large user interaction data)",
        "  - SQLite database (not suitable for high-traffic production)",
        "  - No real-time inventory management or stock tracking",
        "  - Single vendor system (no multi-seller support)",
    ], notes_text=(
        "SPEAKER NOTES - Scope and Limitations:\n\n"
        "Let me explain what this project covers and what it does not.\n\n"
        "SCOPE: The system has 5 product categories - Smartphones, Laptops, Headphones, "
        "Smart Watches, and Accessories. It comes seeded with 20 products, 4 per category. "
        "Users can register, login, browse products, search by keywords, manage their cart, "
        "checkout, and view order history. The recommendation system shows similar products "
        "on the product detail page. Admin can manage everything through Django's built-in admin.\n\n"
        "LIMITATIONS: Since this is an academic project, I did not integrate a real payment gateway "
        "- it works on Cash on Delivery model. The recommendation system uses content-based filtering only, "
        "not collaborative filtering, because collaborative filtering needs large amounts of user "
        "interaction data. I used SQLite which is good for development but not for high-traffic production. "
        "There is no real-time stock tracking, and it is a single-vendor system."
    ), slide_num=6)

    # ================================================================
    # SLIDE 7: System Design Overview (MVT)
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_blue_bar(slide)

    # Title
    txBox = slide.shapes.add_textbox(Inches(0.7), Inches(0.4), Inches(8.6), Inches(0.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "System Design Overview"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    # Blue underline
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.25), Inches(1.2), Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    # MVT Architecture - Left side
    txBox = slide.shapes.add_textbox(Inches(0.7), Inches(1.6), Inches(4.5), Inches(5.0))
    tf = txBox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "Django MVT Architecture"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(12)

    items = [
        ("Model (models.py)", "Defines database structure\nCategory, Product, Cart, CartItem, Order, OrderItem"),
        ("View (views.py)", "Handles business logic using Class-Based Views\nHomeView, ProductDetailView, CheckoutView, etc."),
        ("Template (*.html)", "Renders HTML pages with Django template tags\nbase.html, home.html, product_detail.html, etc."),
        ("URLs (urls.py)", "Maps URL patterns to View classes\n17 URL routes defined for all features"),
    ]

    for label, desc in items:
        p = tf.add_paragraph()
        p.text = label
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(10)

        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(4)

    # Right side - Database models box
    txBox = slide.shapes.add_textbox(Inches(5.5), Inches(1.6), Inches(4.0), Inches(5.0))
    tf = txBox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "Database Models (SQLite)"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(12)

    models_info = [
        "Category: name, description, image",
        "Product: name, price, image, category (FK), description, tags, created_at",
        "Cart: user (OneToOne with User)",
        "CartItem: cart (FK), product (FK), quantity",
        "Order: user, full_name, phone, address, status, total, created_at",
        "OrderItem: order (FK), product (FK), quantity, price",
        "",
        "Key Relationships:",
        "Product -> Category (ForeignKey)",
        "Cart -> User (OneToOneField)",
        "CartItem -> Cart, Product (FK)",
        "Order -> User (ForeignKey)",
        "OrderItem -> Order, Product (FK)",
    ]

    for i, item in enumerate(models_info):
        if i == 0:
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            # Already set above
            p = tf.add_paragraph()
        else:
            p = tf.add_paragraph()
        p.text = item
        if item in ("Key Relationships:", "Database Models (SQLite)"):
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = TEXT_COLOR
        elif item == "":
            p.font.size = Pt(6)
        else:
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(2)
        p.space_after = Pt(2)

    add_footer(slide)
    add_slide_number(slide, 7)

    slide.notes_slide.notes_text_frame.text = (
        "SPEAKER NOTES - System Design Overview:\n\n"
        "TechKart follows Django's MVT architecture - Model, View, Template.\n\n"
        "MODEL layer - defined in models.py - has 6 database models: "
        "Category and Product for the catalog, Cart and CartItem for shopping cart, "
        "and Order and OrderItem for order management. "
        "Product has a ForeignKey to Category. Cart has a OneToOneField with Django's built-in User model. "
        "OrderItem stores the price at the time of purchase, so price changes don't affect past orders.\n\n"
        "VIEW layer - defined in views.py - uses Class-Based Views. "
        "I have HomeView, CategoryListView, ProductListView, ProductDetailView for browsing. "
        "AddToCartView, ViewCartView, UpdateCartView for cart operations. "
        "CheckoutView and BuyNowCheckoutView for placing orders. "
        "RegisterView, LoginView, LogoutView for authentication. "
        "Views that need authentication use the @login_required decorator.\n\n"
        "TEMPLATE layer - I have a base.html that defines the common header, footer, and CSS styles. "
        "All other templates extend this base. The product_detail.html shows the recommendation results.\n\n"
        "URL layer - urls.py maps 17 URL patterns to their respective views. "
        "The project URL configuration includes Django admin at /admin/ and all store URLs at the root."
    )

    # ================================================================
    # SLIDE 8: Recommendation System
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_blue_bar(slide)

    # Title
    txBox = slide.shapes.add_textbox(Inches(0.7), Inches(0.4), Inches(8.6), Inches(0.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Recommendation System"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.25), Inches(1.2), Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    # Left column - How it works
    txBox = slide.shapes.add_textbox(Inches(0.7), Inches(1.6), Inches(4.5), Inches(5.2))
    tf = txBox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "How It Works"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    steps = [
        "1. User views a product (e.g., Samsung Galaxy S24)",
        "2. System fetches all other products as candidates",
        "3. For each candidate, compute similarity score:",
        "",
        "TF-IDF (Term Frequency - Inverse Document Frequency):",
        "   Converts text (tags, name, description) into numerical vectors",
        "   Gives higher weight to unique/important words",
        "   Example: 'samsung' in a Samsung phone gets weighted appropriately",
        "",
        "Cosine Similarity:",
        "   Measures angle between two TF-IDF vectors",
        "   Score 1.0 = identical, 0.0 = completely different",
        "   Formula: cos(A,B) = (A . B) / (|A| x |B|)",
        "",
        "4. Products ranked by total similarity score",
        "5. Top 4 recommended products shown on product page",
    ]

    for step in steps:
        p = tf.add_paragraph()
        p.text = step
        if step.startswith("TF-IDF") or step.startswith("Cosine Similarity:"):
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = TEXT_COLOR
        elif step == "":
            p.font.size = Pt(4)
        elif step.startswith("   "):
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_MUTED
        else:
            p.font.size = Pt(12)
            p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(2)
        p.space_after = Pt(2)

    # Right column - Scoring weights
    txBox = slide.shapes.add_textbox(Inches(5.5), Inches(1.6), Inches(4.0), Inches(5.2))
    tf = txBox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "Scoring Weights"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(12)

    weights = [
        ("Tags Similarity", "30%", "TF-IDF + Cosine Similarity on comma-separated tags"),
        ("Name Similarity", "20%", "TF-IDF + Cosine Similarity on product names"),
        ("Description Similarity", "20%", "TF-IDF + Cosine Similarity on descriptions"),
        ("Specifications Similarity", "20%", "Key-value pair matching of product specs"),
        ("Price Proximity", "10%", "Normalized price difference across all products"),
    ]

    for label, weight, desc in weights:
        p = tf.add_paragraph()
        p.text = f"{label}  -  {weight}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(10)

        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(4)

    # Implementation note
    p = tf.add_paragraph()
    p.text = ""
    p.font.size = Pt(6)
    p = tf.add_paragraph()
    p.text = "Implementation:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEXT_COLOR
    p.space_before = Pt(10)

    impl_items = [
        "recommendation.py - TF-IDF engine (scikit-learn)",
        "views.py - compute_match_score() for tag/category/price/name scoring",
        "product_detail.html - displays top 4 recommendations with match % badge",
    ]
    for item in impl_items:
        p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(2)

    add_footer(slide)
    add_slide_number(slide, 8)

    slide.notes_slide.notes_text_frame.text = (
        "SPEAKER NOTES - Recommendation System:\n\n"
        "This is the core technical feature of TechKart. Let me explain how it works.\n\n"
        "When a user views a product, for example Samsung Galaxy S24, the system fetches all other "
        "products and computes a similarity score for each one.\n\n"
        "The scoring uses two main techniques:\n\n"
        "First, TF-IDF - Term Frequency Inverse Document Frequency. "
        "TF-IDF converts text into numerical vectors. Term Frequency measures how often a word appears "
        "in a document. Inverse Document Frequency reduces the weight of common words. "
        "So a word like 'samsung' in product tags gets a meaningful weight, while a common word like 'the' "
        "gets very low weight. I use scikit-learn's TfidfVectorizer for this.\n\n"
        "Second, Cosine Similarity - it measures the angle between two TF-IDF vectors. "
        "If two products have very similar text, the angle is small and cosine is close to 1. "
        "If completely different, cosine is 0. The formula is dot product of A and B divided by "
        "the product of their magnitudes.\n\n"
        "The system has two implementation files: recommendation.py uses scikit-learn for the full TF-IDF approach "
        "with 5 weighted factors - tags 30%, name 20%, description 20%, specifications 20%, price 10%. "
        "views.py has a simpler compute_match_score function that uses tag overlap, category matching, "
        "price proximity, and name word overlap for scoring up to 100 points.\n\n"
        "The top 4 products with highest scores are displayed on the product detail page "
        "with color-coded match percentage badges - green for high match, yellow for medium, red for low."
    )

    # ================================================================
    # SLIDE 9: System Features
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_blue_bar(slide)

    txBox = slide.shapes.add_textbox(Inches(0.7), Inches(0.4), Inches(8.6), Inches(0.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "System Features"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.25), Inches(1.2), Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    # Left column - User Features
    txBox = slide.shapes.add_textbox(Inches(0.7), Inches(1.6), Inches(4.2), Inches(5.0))
    tf = txBox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "User Features"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(8)

    user_features = [
        ("User Authentication", "Register, Login, Logout with session management"),
        ("Home Page", "Hero section, 6 categories, 8 latest products, search bar"),
        ("Product Browsing", "Browse by category, view all products, keyword search (name/tags/description)"),
        ("Product Detail", "Full product info, tags, price, Add to Cart + Buy Now buttons"),
        ("Smart Recommendations", "Top 4 similar products with match % score and color-coded badges"),
        ("Shopping Cart", "Add/remove items, increase/decrease quantity, subtotal calculation"),
        ("Checkout", "Cart checkout + direct Buy Now, delivery form, order confirmation"),
        ("Order History", "View all past orders with status tracking"),
    ]

    for label, desc in user_features:
        p = tf.add_paragraph()
        p.text = label
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(6)
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(2)

    # Right column - Admin + Technical
    txBox = slide.shapes.add_textbox(Inches(5.3), Inches(1.6), Inches(4.2), Inches(5.0))
    tf = txBox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "Admin Features"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(8)

    admin_features = [
        ("Product Management", "Add, edit, delete products with image upload"),
        ("Category Management", "Create and manage product categories"),
        ("Order Management", "View orders, update status (Pending/Confirmed/Delivered/Cancelled)"),
        ("User Management", "View registered users via Django admin"),
    ]

    for label, desc in admin_features:
        p = tf.add_paragraph()
        p.text = label
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(6)
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(2)

    p = tf.add_paragraph()
    p.text = ""
    p.font.size = Pt(8)

    p = tf.add_paragraph()
    p.text = "Technical Features"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_before = Pt(8)

    tech_features = [
        ("Class-Based Views", "Clean, organized view logic with Django CBVs"),
        ("CSRF Protection", "All forms use Django CSRF middleware"),
        ("Responsive Design", "Mobile-friendly with CSS media queries"),
        ("Custom Management Commands", "seed_products for database seeding"),
    ]

    for label, desc in tech_features:
        p = tf.add_paragraph()
        p.text = label
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(6)
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(2)

    add_footer(slide)
    add_slide_number(slide, 9)

    slide.notes_slide.notes_text_frame.text = (
        "SPEAKER NOTES - System Features:\n\n"
        "TechKart has three categories of features.\n\n"
        "USER FEATURES: Users can register and login. The home page shows a hero banner with search, "
        "6 categories in a grid, and 8 latest products. Users can browse products by category or search "
        "by keywords - the search works on product name, description, and tags using Django's Q objects.\n\n"
        "The product detail page shows full product information with tags displayed as badges. "
        "Logged-in users see Add to Cart and Buy Now buttons. Below the product, "
        "the recommendation system shows the top 4 similar products with color-coded match percentage badges.\n\n"
        "The shopping cart supports add, remove, increase/decrease quantity. "
        "There are two checkout options - regular cart checkout and direct Buy Now which bypasses the cart. "
        "Users can view their order history with all past orders.\n\n"
        "ADMIN FEATURES: Admins use Django's built-in admin panel to manage products, categories, and orders. "
        "Order status can be updated from Pending to Confirmed, Delivered, or Cancelled.\n\n"
        "TECHNICAL FEATURES: I used Class-Based Views throughout for clean code organization. "
        "Django's CSRF middleware protects all forms. The frontend is responsive with media queries. "
        "I also created a custom management command 'seed_products' that populates the database with 20 "
        "sample products across 5 categories."
    )

    # ================================================================
    # SLIDE 10: Testing Overview
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Testing Overview", [
        "UNIT TESTING:",
        "  - Model methods tested: Cart.get_total(), Cart.get_item_count(), OrderItem.get_subtotal()",
        "  - View logic tested: search filtering with Q objects, cart operations",
        "  - Recommendation scoring: compute_match_score() with known product pairs",
        "  - URL routing: all 17 URL patterns resolve correctly",
        "",
        "SYSTEM TESTING:",
        "  - End-to-end user flow: Register -> Login -> Browse -> Search -> Add to Cart -> Checkout -> Order",
        "  - Cart operations: add, increase, decrease, remove items",
        "  - Recommendation display: match badges shown on product detail page",
        "  - Admin panel: product/category/order CRUD operations",
        "  - Authentication: login required for cart and checkout (redirects to login page)",
        "  - Edge cases: empty cart checkout blocked, duplicate username prevented",
        "",
        "TOOLS: Django TestCase, manual browser testing, Django admin panel verification",
    ], notes_text=(
        "SPEAKER NOTES - Testing Overview:\n\n"
        "I performed both unit testing and system testing.\n\n"
        "UNIT TESTING: I tested individual model methods like get_total() which sums all cart item subtotals, "
        "get_item_count() which counts total quantity in cart, and get_subtotal() which multiplies price by quantity. "
        "I tested the search functionality which uses Django Q objects to filter by name, description, and tags. "
        "For the recommendation system, I tested compute_match_score() with known product pairs to verify "
        "that similar products get higher scores. I also verified all 17 URL patterns resolve correctly.\n\n"
        "SYSTEM TESTING: I tested the complete user flow from registration to order placement. "
        "Cart operations were tested - adding items, increasing and decreasing quantity, removing items. "
        "I verified that the recommendation system displays properly with color-coded badges. "
        "Admin panel CRUD operations were tested for products, categories, and orders. "
        "Authentication enforcement was tested - accessing cart or checkout without login redirects to login page. "
        "Edge cases like trying to checkout with an empty cart (blocked with error message) "
        "and registering with a duplicate username (shows error) were also verified."
    ), slide_num=10)

    # ================================================================
    # SLIDE 11: Conclusion
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Conclusion", [
        "Successfully developed TechKart - a full-stack e-commerce application",
        "Implemented content-based Product Recommendation System using TF-IDF + Cosine Similarity",
        "Django MVT architecture provides clean separation of concerns",
        "System handles complete shopping workflow: browse, search, cart, checkout, orders",
        "Recommendation engine demonstrates practical application of NLP in e-commerce",
        "Content-based approach solves the cold-start problem (no user history needed)",
        "Admin panel enables complete store management through Django admin",
        "Project fulfills all objectives defined in the BCA Project-II proposal",
        "Demonstrates integration of machine learning techniques with web development",
    ], notes_text=(
        "SPEAKER NOTES - Conclusion:\n\n"
        "In conclusion, I successfully developed TechKart as a complete e-commerce application "
        "that integrates a content-based product recommendation system.\n\n"
        "The system demonstrates practical application of NLP techniques - specifically TF-IDF and "
        "Cosine Similarity - in an e-commerce context. The recommendation engine analyzes product "
        "attributes and computes similarity scores to suggest relevant products.\n\n"
        "The Django MVT architecture provided a clean separation between data models, business logic, "
        "and presentation. Class-Based Views made the code organized and maintainable.\n\n"
        "A key advantage of content-based filtering is that it solves the cold-start problem. "
        "Unlike collaborative filtering which needs user purchase history, our system can recommend "
        "products based solely on product attributes. This works from day one for new users.\n\n"
        "All objectives defined in the project proposal have been achieved, "
        "and the project demonstrates how machine learning techniques can be integrated "
        "with web development frameworks for practical applications."
    ), slide_num=11)

    # ================================================================
    # SLIDE 12: Future Improvements
    # ================================================================
    slide = prs.slides.add_slide(blank_layout)
    add_title_and_bullets(slide, "Future Improvements", [
        "Payment Gateway Integration (eSewa, Khalti, or Stripe)",
        "Hybrid Recommendation: combine content-based + collaborative filtering",
        "User ratings and reviews system for better recommendations",
        "Wishlist functionality for saving products",
        "Product inventory and stock management",
        "Email notifications for order status updates",
        "Migration to PostgreSQL for production scalability",
        "REST API development using Django REST Framework",
        "Mobile application using React Native or Flutter",
        "Advanced search with filters (price range, brand, rating)",
        "Multi-vendor marketplace support",
    ], notes_text=(
        "SPEAKER NOTES - Future Improvements:\n\n"
        "There are several improvements that can be made to TechKart in the future.\n\n"
        "First, integrating a real payment gateway like eSewa or Khalti which are popular in Nepal, "
        "or international gateways like Stripe.\n\n"
        "Second, implementing a hybrid recommendation system that combines content-based filtering "
        "with collaborative filtering. This would use both product attributes and user behavior data "
        "for more accurate recommendations.\n\n"
        "Third, adding user ratings and reviews which would provide additional signals for the "
        "recommendation engine and help other users make purchasing decisions.\n\n"
        "Other improvements include wishlist functionality, inventory management, "
        "email notifications for order updates, migrating from SQLite to PostgreSQL for production, "
        "building a REST API with Django REST Framework for mobile apps, "
        "and developing a mobile application using React Native or Flutter.\n\n"
        "Thank you. I am ready for questions."
    ), slide_num=12)

    # Save
    output_path = "/home/user/PYTHON_All_IN_ONE/techkart/TechKart_Presentation_CAPJ356.pptx"
    prs.save(output_path)
    print(f"Presentation saved to: {output_path}")
    return output_path


if __name__ == "__main__":
    create_presentation()
