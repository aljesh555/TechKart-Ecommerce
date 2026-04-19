"""
Generate a Word document explaining TechKart's Recommendation System in plain language.
"""

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(15, 23, 42)
    return h


def add_text(doc, text, bold=False, italic=False, size=11, spacing=6):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    p.paragraph_format.space_after = Pt(spacing)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(text, style='List Bullet')
    for run in p.runs:
        run.font.size = Pt(11)
    return p


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(10)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(10)
    doc.add_paragraph()
    return table


def create_document():
    doc = Document()
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)

    # ── Title Page ──
    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("TRIBHUVAN UNIVERSITY")
    run.font.size = Pt(14)
    run.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Faculty of Humanities and Social Sciences\nBCA Programme")
    run.font.size = Pt(12)

    doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Product Recommendation System")
    run.font.size = Pt(22)
    run.bold = True
    run.font.color.rgb = RGBColor(13, 110, 253)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Detailed Technical Documentation")
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(107, 114, 128)

    doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(
        "TechKart \u2013 An E-Commerce Website with Product Recommendation System\n"
        "Project-II (CAPJ356)"
    )
    run.font.size = Pt(12)

    for _ in range(3):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(
        "Submitted By: [Student Name]  |  [Roll No.]  |  BCA 8th Semester\n"
        "Supervised By: [Supervisor Name]\n"
        "[College Name], [Location]"
    )
    run.font.size = Pt(11)

    doc.add_page_break()

    # ── Table of Contents ──
    add_heading(doc, "Table of Contents", 1)
    toc = [
        "1. What is a Recommendation System?",
        "2. Types of Recommendation Systems",
        "3. Why Content-Based Filtering was Chosen for TechKart",
        "4. How the Recommendation System Works in TechKart",
        "5. Step 1 \u2013 Candidate Selection",
        "6. Step 2 \u2013 Scoring Algorithm (Four Factors Explained)",
        "   6.1 Factor 1: Tag Matching (50 Points)",
        "   6.2 Factor 2: Same Category Check (20 Points)",
        "   6.3 Factor 3: Price Proximity (20 Points)",
        "   6.4 Factor 4: Name Word Overlap (10 Points)",
        "7. Worked Example \u2013 Samsung Galaxy S24 vs OnePlus 12",
        "8. Worked Example \u2013 Samsung Galaxy S24 vs Apple iPhone 15",
        "9. Worked Example \u2013 Samsung Galaxy S24 vs Sony WH-1000XM5 (Cross-Category)",
        "10. The Advanced TF-IDF Engine (recommendation.py)",
        "   10.1 What is TF-IDF?",
        "   10.2 What is Term Frequency?",
        "   10.3 What is Inverse Document Frequency?",
        "   10.4 How TF-IDF Combines Both",
        "   10.5 What is Cosine Similarity?",
        "   10.6 Specification Similarity",
        "   10.7 Price Similarity",
        "   10.8 Weighted Scoring in the TF-IDF Engine",
        "11. How Recommendations are Displayed on the Website",
        "12. Complete Flow \u2013 From User Click to Recommendation Display",
        "13. Comparison of Both Implementations",
        "14. Strengths of the Recommendation System",
        "15. Limitations of the Recommendation System",
        "16. Viva Questions and Answers",
    ]
    for item in toc:
        p = doc.add_paragraph()
        run = p.add_run(item)
        run.font.size = Pt(11)
        p.paragraph_format.space_after = Pt(2)

    doc.add_page_break()

    # ── 1. What is a Recommendation System ──
    add_heading(doc, "1. What is a Recommendation System?", 1)
    add_text(doc,
        "A recommendation system is a type of software that suggests relevant items to users. "
        "It is used by major platforms like Amazon, Netflix, YouTube, and Spotify to show users "
        "products, movies, videos, or songs that they are likely to be interested in."
    )
    add_text(doc,
        "In TechKart, the recommendation system suggests similar electronic products when a user "
        "views any product. For example, if a user is looking at the Samsung Galaxy S24 smartphone, "
        "the system automatically finds and displays other smartphones or gadgets that are similar "
        "to it. These recommendations appear at the bottom of the product detail page under the "
        "heading \"Recommended Products\"."
    )
    add_text(doc,
        "The purpose of a recommendation system in e-commerce is to help users discover products "
        "they might not find on their own, reduce the time users spend searching, increase user "
        "satisfaction, and encourage users to explore more products on the platform."
    )

    # ── 2. Types ──
    add_heading(doc, "2. Types of Recommendation Systems", 1)

    add_text(doc, "There are three main types of recommendation systems used in the industry:", bold=True)

    add_heading(doc, "a) Content-Based Filtering", 2)
    add_text(doc,
        "This approach recommends items that are similar to what the user is currently viewing. "
        "It works by analyzing the attributes or features of the items themselves. For example, "
        "if a user is viewing a Samsung smartphone with tags like \"5G, AMOLED, Snapdragon\", the "
        "system looks for other products that share these same features."
    )
    add_bullet(doc, "Analyzes item features like tags, name, description, category, and price")
    add_bullet(doc, "Does not need user purchase history or user behavior data")
    add_bullet(doc, "Works immediately even for brand new users")
    add_bullet(doc, "This is the approach used in TechKart")

    add_heading(doc, "b) Collaborative Filtering", 2)
    add_text(doc,
        "This approach recommends items based on what other similar users liked. It looks at "
        "patterns in user behavior. For example, if User A and User B both bought smartphones "
        "and headphones, and User A also bought a smartwatch, the system would recommend the "
        "smartwatch to User B because they have similar purchasing patterns."
    )
    add_bullet(doc, "Requires large amounts of user interaction data (purchases, ratings, clicks)")
    add_bullet(doc, "Cannot work for new users who have no history (cold-start problem)")
    add_bullet(doc, "Used by Amazon (\"Customers who bought this also bought...\")")
    add_bullet(doc, "Not used in TechKart because it requires a large active user base")

    add_heading(doc, "c) Hybrid Approach", 2)
    add_text(doc,
        "This approach combines both content-based and collaborative filtering to get the best "
        "of both worlds. Netflix and Spotify use hybrid systems. They use content features "
        "(genre, actors, music style) combined with user behavior (what you watched, what you "
        "liked) to give highly personalized recommendations."
    )
    add_bullet(doc, "Most accurate but most complex to implement")
    add_bullet(doc, "Requires both product data and user behavior data")
    add_bullet(doc, "Listed as a future improvement for TechKart")

    # ── 3. Why Content-Based ──
    add_heading(doc, "3. Why Content-Based Filtering was Chosen for TechKart", 1)

    add_text(doc, "Content-based filtering was chosen for TechKart for the following reasons:", bold=True)

    add_text(doc, "Solving the Cold-Start Problem", bold=True)
    add_text(doc,
        "The cold-start problem is a well-known challenge in recommendation systems. It occurs "
        "when a new user joins a platform and has no purchase history, no ratings, and no "
        "browsing data. Collaborative filtering systems cannot recommend anything to such users "
        "because they have nothing to base their recommendations on. Content-based filtering "
        "completely avoids this problem because it only looks at product attributes, not user data. "
        "Even the very first visitor to TechKart sees relevant recommendations."
    )

    add_text(doc, "Small User Base", bold=True)
    add_text(doc,
        "Since TechKart is an academic project, it does not have thousands of active users. "
        "Collaborative filtering needs a large number of users with diverse purchase histories "
        "to find meaningful patterns. With a small user base, collaborative filtering would "
        "produce poor or random recommendations."
    )

    add_text(doc, "Rich Product Data Available", bold=True)
    add_text(doc,
        "Each product in TechKart has detailed attributes: a name, a category, comma-separated "
        "tags describing key features, a text description, product specifications as key-value "
        "pairs, and a price. This rich data gives the content-based system plenty of information "
        "to analyze and compare products."
    )

    add_text(doc, "Transparency and Explainability", bold=True)
    add_text(doc,
        "Content-based recommendations are easy to explain. We can say exactly why a product "
        "was recommended: \"It shares 5 out of 8 tags with the product you are viewing, it is "
        "in the same category, and it has a similar price.\" This transparency is valuable in "
        "an academic project where the methodology must be clearly explained during viva."
    )

    add_text(doc, "Academic Demonstration of NLP Techniques", bold=True)
    add_text(doc,
        "Content-based filtering allows the project to demonstrate important Natural Language "
        "Processing techniques such as TF-IDF (Term Frequency \u2013 Inverse Document Frequency) "
        "and Cosine Similarity, which are part of the BCA curriculum and valuable for academic evaluation."
    )

    # ── 4. How it works ──
    add_heading(doc, "4. How the Recommendation System Works in TechKart", 1)
    add_text(doc,
        "The recommendation system in TechKart works in a series of clear steps whenever a user "
        "visits a product page. The entire process happens in the background within milliseconds, "
        "and the user sees the recommended products displayed at the bottom of the page."
    )
    add_text(doc, "The process can be summarized as follows:", bold=True)
    add_bullet(doc, "The user clicks on a product to view its details")
    add_bullet(doc, "The system identifies candidate products that could potentially be similar")
    add_bullet(doc, "Each candidate is scored based on how similar it is to the viewed product")
    add_bullet(doc, "The top 4 highest-scoring products are selected as recommendations")
    add_bullet(doc, "These 4 products are displayed with their match percentage and color-coded badges")

    add_text(doc,
        "TechKart has two implementations of the recommendation logic. The first is a simpler "
        "scoring system defined in views.py that is actively used on the website. The second is "
        "an advanced engine in recommendation.py that uses machine learning techniques from the "
        "scikit-learn library. Both are explained in detail in the following sections."
    )

    # ── 5. Candidate Selection ──
    add_heading(doc, "5. Step 1 \u2013 Candidate Selection", 1)
    add_text(doc,
        "Before the system can score products, it first needs to decide which products to even "
        "consider as potential recommendations. This is called candidate selection. It would be "
        "wasteful to compare the viewed product against every single product in the database, "
        "especially if the database has hundreds or thousands of products."
    )
    add_text(doc, "The candidate selection works as follows:", bold=True)
    add_text(doc,
        "First, the system extracts all the tags from the product the user is viewing. For example, "
        "if the user is viewing the Samsung Galaxy S24, the tags are: samsung, android, snapdragon, "
        "5g, amoled, flagship, smartphone, galaxy."
    )
    add_text(doc,
        "Then, it searches the database for all products that meet either of these conditions: "
        "the product belongs to the same category as the viewed product (in this case, Smartphones), "
        "OR the product has at least one tag in common with the viewed product."
    )
    add_text(doc,
        "The current product itself is excluded from the results to avoid recommending the same "
        "product back to the user. Duplicate results are also removed."
    )
    add_text(doc,
        "This filtering step is an optimization. Instead of scoring all 20+ products in the database, "
        "the system only scores the relevant subset. For example, if the user views a Samsung smartphone, "
        "the candidates would include other smartphones (same category) and any product from other "
        "categories that happens to share a tag like \"5g\" or \"wireless\". Products with absolutely "
        "no relationship would be excluded, making the system faster and more accurate."
    )

    # ── 6. Scoring Algorithm ──
    add_heading(doc, "6. Step 2 \u2013 Scoring Algorithm (Four Factors Explained)", 1)
    add_text(doc,
        "Once the candidates are selected, each one is scored against the viewed product. The "
        "scoring system evaluates similarity across four factors, with a maximum total score of "
        "100 points. A higher score means the candidate is more similar to the viewed product."
    )
    add_table(doc,
        ["Factor", "Maximum Points", "What It Measures"],
        [
            ["Tag Matching", "50 points", "How many product tags are shared between the two products"],
            ["Same Category", "20 points", "Whether both products belong to the same category"],
            ["Price Proximity", "20 points", "How close the two products are in price"],
            ["Name Word Overlap", "10 points", "How many meaningful words are shared in the product names"],
        ]
    )

    # 6.1
    add_heading(doc, "6.1 Factor 1: Tag Matching (50 Points)", 2)
    add_text(doc,
        "This is the most heavily weighted factor, contributing up to 50 out of 100 points. "
        "Tags are comma-separated keywords that describe the key features of a product. For "
        "example, the Samsung Galaxy S24 has tags: samsung, android, snapdragon, 5g, amoled, "
        "flagship, smartphone, galaxy."
    )
    add_text(doc, "How the scoring works:", bold=True)
    add_text(doc,
        "The system takes all the tags from the source product (the one being viewed) and all "
        "the tags from the candidate product. It then finds how many tags are common between "
        "the two. The score is calculated as the number of matching tags divided by the total "
        "number of tags in the source product, multiplied by 50."
    )
    add_text(doc,
        "For example, if the source product has 8 tags and the candidate shares 5 of them, "
        "the tag score would be (5 divided by 8) multiplied by 50, which equals 31.25 points."
    )
    add_text(doc,
        "Tags carry the highest weight because they are manually curated keywords that best "
        "describe what a product is. Two products sharing many tags are very likely to be "
        "genuinely similar."
    )

    # 6.2
    add_heading(doc, "6.2 Factor 2: Same Category Check (20 Points)", 2)
    add_text(doc,
        "This is a simple yes-or-no check. If both products belong to the same category "
        "(for example, both are Smartphones, or both are Headphones), the candidate gets "
        "a full 20 points. If they are in different categories, it gets 0 points."
    )
    add_text(doc,
        "This factor is important because products in the same category are naturally more "
        "comparable. A user viewing a laptop is more likely to be interested in another laptop "
        "than in a keyboard, even if both share some tags like \"wireless\" or \"bluetooth\"."
    )

    # 6.3
    add_heading(doc, "6.3 Factor 3: Price Proximity (20 Points)", 2)
    add_text(doc,
        "This factor measures how close the two products are in price. The idea is that a user "
        "viewing a product at Rs 85,000 is more likely to be interested in products within a "
        "similar price range rather than products at Rs 3,500 or Rs 235,000."
    )
    add_text(doc, "How the scoring works:", bold=True)
    add_text(doc,
        "The system calculates the absolute difference between the two prices and divides it "
        "by the source product's price. This gives a ratio representing how different the prices "
        "are. If this ratio is greater than 1.0 (meaning the candidate costs more than double or "
        "less than half), the score is 0. Otherwise, the score is 20 multiplied by (1 minus the ratio)."
    )
    add_text(doc,
        "For example, comparing Rs 85,000 with Rs 74,000: the difference is Rs 11,000. The ratio "
        "is 11,000 divided by 85,000 which is 0.129. The score is 20 multiplied by (1 minus 0.129) "
        "which equals 17.42 points. Since the prices are close, the score is high."
    )
    add_text(doc,
        "Comparing Rs 85,000 with Rs 32,000: the difference is Rs 53,000. The ratio is 53,000 "
        "divided by 85,000 which is 0.624. The score is 20 multiplied by (1 minus 0.624) which "
        "equals 7.53 points. Since the prices are further apart, the score is lower."
    )

    # 6.4
    add_heading(doc, "6.4 Factor 4: Name Word Overlap (10 Points)", 2)
    add_text(doc,
        "This factor checks whether the product names share any meaningful words. It splits "
        "both product names into individual words, converts them to lowercase, and finds "
        "common words. Only words with more than 2 characters are considered, to avoid matching "
        "on short meaningless strings like \"12\" or \"S2\"."
    )
    add_text(doc,
        "Each common word contributes 5 points, with a maximum cap of 10 points. For example, "
        "if \"Dell XPS 15\" is compared with \"Dell XPS 13\", the common words are \"dell\" and "
        "\"xps\" (both longer than 2 characters). That gives 2 words multiplied by 5 points "
        "each, totaling 10 points (which hits the cap)."
    )
    add_text(doc,
        "However, comparing \"Samsung Galaxy S24\" with \"OnePlus 12\" yields no common words "
        "longer than 2 characters, so the score is 0 points."
    )

    add_text(doc,
        "The final score is the sum of all four factors, capped at a maximum of 100 points. "
        "This score is then displayed as a percentage on the product page.",
        bold=True
    )

    doc.add_page_break()

    # ── 7. Worked Example 1 ──
    add_heading(doc, "7. Worked Example \u2013 Samsung Galaxy S24 vs OnePlus 12", 1)

    add_text(doc, "Source Product: Samsung Galaxy S24", bold=True)
    add_bullet(doc, "Price: Rs 85,000")
    add_bullet(doc, "Category: Smartphones")
    add_bullet(doc, "Tags: samsung, android, snapdragon, 5g, amoled, flagship, smartphone, galaxy (8 tags)")

    add_text(doc, "Candidate Product: OnePlus 12", bold=True)
    add_bullet(doc, "Price: Rs 74,000")
    add_bullet(doc, "Category: Smartphones")
    add_bullet(doc, "Tags: oneplus, android, snapdragon, 5g, amoled, fast charging, smartphone (7 tags)")

    add_text(doc, "Factor 1 \u2013 Tag Matching:", bold=True)
    add_text(doc,
        "The common tags between the two products are: android, snapdragon, 5g, amoled, and smartphone. "
        "That is 5 matching tags out of the source product's 8 total tags. "
        "The score is (5 divided by 8) multiplied by 50 = 31.25 points."
    )

    add_text(doc, "Factor 2 \u2013 Same Category:", bold=True)
    add_text(doc,
        "Both products are in the Smartphones category. Score = 20 points."
    )

    add_text(doc, "Factor 3 \u2013 Price Proximity:", bold=True)
    add_text(doc,
        "The price difference is Rs 85,000 minus Rs 74,000 = Rs 11,000. "
        "The ratio is 11,000 divided by 85,000 = 0.129. "
        "The score is 20 multiplied by (1 minus 0.129) = 17.42 points."
    )

    add_text(doc, "Factor 4 \u2013 Name Word Overlap:", bold=True)
    add_text(doc,
        "\"Samsung Galaxy S24\" and \"OnePlus 12\" share no common words longer than 2 characters. "
        "Score = 0 points."
    )

    add_text(doc, "Total Score: 31.25 + 20 + 17.42 + 0 = 68.67, rounded to 69 points (69% match).", bold=True)
    add_text(doc, "This would display as a yellow badge on the website (medium similarity).", italic=True)

    # ── 8. Worked Example 2 ──
    add_heading(doc, "8. Worked Example \u2013 Samsung Galaxy S24 vs Apple iPhone 15", 1)

    add_text(doc, "Source Product: Samsung Galaxy S24", bold=True)
    add_bullet(doc, "Tags: samsung, android, snapdragon, 5g, amoled, flagship, smartphone, galaxy (8 tags)")

    add_text(doc, "Candidate Product: Apple iPhone 15", bold=True)
    add_bullet(doc, "Price: Rs 110,000 | Category: Smartphones")
    add_bullet(doc, "Tags: apple, iphone, ios, 5g, a16bionic, flagship, smartphone, camera (8 tags)")

    add_text(doc, "Factor 1 \u2013 Tag Matching:", bold=True)
    add_text(doc,
        "Common tags: 5g, flagship, smartphone. That is 3 out of 8. "
        "Score = (3 divided by 8) multiplied by 50 = 18.75 points."
    )
    add_text(doc, "Factor 2 \u2013 Same Category:", bold=True)
    add_text(doc, "Both are Smartphones. Score = 20 points.")

    add_text(doc, "Factor 3 \u2013 Price Proximity:", bold=True)
    add_text(doc,
        "Price difference = Rs 25,000. Ratio = 25,000 / 85,000 = 0.294. "
        "Score = 20 multiplied by (1 minus 0.294) = 14.12 points."
    )
    add_text(doc, "Factor 4 \u2013 Name Word Overlap:", bold=True)
    add_text(doc, "No common words longer than 2 characters. Score = 0 points.")

    add_text(doc, "Total Score: 18.75 + 20 + 14.12 + 0 = 52.87, rounded to 53 points (53% match).", bold=True)
    add_text(doc,
        "This is lower than OnePlus 12 because the iPhone shares fewer tags with the Samsung "
        "(different OS, different processor brand). The system correctly identifies that OnePlus 12 "
        "is more similar to Samsung Galaxy S24 than Apple iPhone 15.",
        italic=True
    )

    # ── 9. Worked Example 3 ──
    add_heading(doc, "9. Worked Example \u2013 Samsung Galaxy S24 vs Sony WH-1000XM5 (Cross-Category)", 1)

    add_text(doc, "Source Product: Samsung Galaxy S24 (Smartphones, Rs 85,000)", bold=True)
    add_text(doc, "Candidate Product: Sony WH-1000XM5 (Headphones, Rs 32,000)", bold=True)

    add_text(doc, "Factor 1 \u2013 Tag Matching:", bold=True)
    add_text(doc,
        "Samsung tags include samsung, android, snapdragon, 5g, amoled, flagship, smartphone, galaxy. "
        "Sony tags include sony, headphones, noise cancelling, wireless, bluetooth, anc, premium, audio. "
        "There are zero common tags. Score = 0 points."
    )
    add_text(doc, "Factor 2 \u2013 Same Category:", bold=True)
    add_text(doc, "Smartphones vs Headphones \u2013 different categories. Score = 0 points.")

    add_text(doc, "Factor 3 \u2013 Price Proximity:", bold=True)
    add_text(doc,
        "Price difference = Rs 53,000. Ratio = 53,000 / 85,000 = 0.624. "
        "Score = 20 multiplied by (1 minus 0.624) = 7.53 points."
    )
    add_text(doc, "Factor 4 \u2013 Name Word Overlap:", bold=True)
    add_text(doc, "No common words. Score = 0 points.")

    add_text(doc, "Total Score: 0 + 0 + 7.53 + 0 = 7.53, rounded to 8 points (8% match).", bold=True)
    add_text(doc,
        "This very low score demonstrates that the system correctly identifies cross-category "
        "products with no shared features as highly dissimilar. This product would not appear in "
        "the top 4 recommendations because other smartphones would score much higher.",
        italic=True
    )

    doc.add_page_break()

    # ── 10. TF-IDF Engine ──
    add_heading(doc, "10. The Advanced TF-IDF Engine (recommendation.py)", 1)
    add_text(doc,
        "In addition to the simple scoring system described above, TechKart also contains an "
        "advanced recommendation engine in a separate file called recommendation.py. This engine "
        "uses machine learning techniques from the scikit-learn library, specifically TF-IDF "
        "vectorization and Cosine Similarity. This section explains these concepts in detail."
    )

    # 10.1
    add_heading(doc, "10.1 What is TF-IDF?", 2)
    add_text(doc,
        "TF-IDF stands for Term Frequency \u2013 Inverse Document Frequency. It is a numerical "
        "technique used in Natural Language Processing (NLP) to determine how important a word "
        "is within a document relative to a collection of documents. In TechKart, each product's "
        "text (tags, name, description) is treated as a document."
    )
    add_text(doc,
        "TF-IDF converts text into numbers. This is necessary because computers cannot directly "
        "compare text \u2013 they need numerical values. TF-IDF is smarter than simple word counting "
        "because it gives higher importance to words that are unique and distinctive, while reducing "
        "the importance of common words that appear everywhere."
    )

    # 10.2
    add_heading(doc, "10.2 What is Term Frequency (TF)?", 2)
    add_text(doc,
        "Term Frequency measures how often a specific word appears in a single document. The "
        "formula is: the number of times a word appears in the document divided by the total "
        "number of words in that document."
    )
    add_text(doc,
        "For example, consider the tags of Samsung Galaxy S24: \"samsung, android, snapdragon, "
        "5g, amoled, flagship, smartphone, galaxy\". This has 8 words. The word \"samsung\" "
        "appears once, so its Term Frequency is 1 divided by 8, which equals 0.125. Similarly, "
        "\"android\" has a TF of 0.125. Every word here appears exactly once, so they all have "
        "the same TF value."
    )
    add_text(doc,
        "If a product description mentioned \"camera\" three times in a 20-word text, its TF "
        "would be 3 divided by 20 = 0.15, indicating that \"camera\" is a relatively important "
        "word in that description."
    )

    # 10.3
    add_heading(doc, "10.3 What is Inverse Document Frequency (IDF)?", 2)
    add_text(doc,
        "Inverse Document Frequency measures how unique or rare a word is across all documents "
        "in the collection. The formula is: the logarithm of the total number of documents "
        "divided by the number of documents that contain the word."
    )
    add_text(doc,
        "Consider two product tag sets as our collection:"
    )
    add_bullet(doc, "Product A tags: \"samsung, android, snapdragon, 5g, amoled, flagship, smartphone, galaxy\"")
    add_bullet(doc, "Product B tags: \"oneplus, android, snapdragon, 5g, amoled, fast charging, smartphone\"")
    add_text(doc,
        "The word \"android\" appears in both products (2 out of 2 documents). Its IDF is "
        "log(2/2) = log(1) = 0. This means \"android\" is considered unimportant because it "
        "appears everywhere \u2013 it does not help distinguish between the two products."
    )
    add_text(doc,
        "The word \"samsung\" appears in only Product A (1 out of 2 documents). Its IDF is "
        "log(2/1) = log(2) = 0.693. This is a higher value, meaning \"samsung\" is considered "
        "more important because it is unique to one product and helps distinguish it from others."
    )
    add_text(doc,
        "This is the key insight of IDF: common words that appear in many products (like "
        "\"smartphone\", \"wireless\", \"bluetooth\") get low IDF scores, while distinctive words "
        "that are unique to certain products (like brand names \"samsung\", \"apple\", \"bose\") "
        "get high IDF scores."
    )

    # 10.4
    add_heading(doc, "10.4 How TF-IDF Combines Both", 2)
    add_text(doc,
        "The final TF-IDF score for each word is simply TF multiplied by IDF. This means a word "
        "gets a high TF-IDF score only if it appears frequently in the current document (high TF) "
        "AND is rare across all documents (high IDF)."
    )
    add_text(doc,
        "For the word \"android\" in Product A: TF = 0.125, IDF = 0 (appears in both products). "
        "TF-IDF = 0.125 multiplied by 0 = 0. The word \"android\" effectively has zero importance "
        "for distinguishing products because every product has it."
    )
    add_text(doc,
        "For the word \"samsung\" in Product A: TF = 0.125, IDF = 0.693. "
        "TF-IDF = 0.125 multiplied by 0.693 = 0.087. This is a meaningful positive value, "
        "indicating that \"samsung\" is a distinguishing feature of this product."
    )
    add_text(doc,
        "After computing TF-IDF for every word, each product is represented as a vector (a list "
        "of numbers). Each number corresponds to a word, and its value represents how important "
        "that word is to the product. These vectors can then be compared using Cosine Similarity."
    )

    # 10.5
    add_heading(doc, "10.5 What is Cosine Similarity?", 2)
    add_text(doc,
        "Once products are converted into numerical vectors by TF-IDF, we need a way to measure "
        "how similar two vectors are. Cosine Similarity does exactly this. It measures the cosine "
        "of the angle between two vectors in a multi-dimensional space."
    )
    add_text(doc,
        "The formula is: the dot product of vectors A and B, divided by the product of their "
        "magnitudes. The dot product is calculated by multiplying corresponding elements of the "
        "two vectors and adding them up. The magnitude of a vector is the square root of the "
        "sum of squares of its elements."
    )
    add_text(doc, "The result ranges from 0 to 1 for TF-IDF vectors:", bold=True)
    add_bullet(doc, "1.0 means the two products have identical text (vectors point in the same direction)")
    add_bullet(doc, "0.0 means the two products have completely different text (vectors are perpendicular)")
    add_bullet(doc, "Values between 0 and 1 indicate partial similarity")

    add_text(doc, "Why Cosine Similarity instead of simple distance?", bold=True)
    add_text(doc,
        "Cosine Similarity measures the direction of vectors, not their length. This is important "
        "because a product with a long description and a product with a short description might "
        "talk about the same topic. Simple distance measurement would say they are far apart "
        "(because one has more words), but Cosine Similarity correctly identifies them as similar "
        "because the words they use point in the same direction."
    )
    add_text(doc, "A simple analogy:", bold=True)
    add_text(doc,
        "Imagine two arrows drawn on a piece of paper. One arrow is short and the other is long, "
        "but both point in the same direction (say, towards the top-right corner). Cosine Similarity "
        "would say these arrows are very similar (score close to 1.0) because they point the same way, "
        "even though one is longer. If a third arrow pointed towards the bottom-left, Cosine Similarity "
        "would correctly say it is very different (score close to 0.0) from the first two."
    )

    # 10.6
    add_heading(doc, "10.6 Specification Similarity", 2)
    add_text(doc,
        "Product specifications are structured data stored as key-value pairs. For example, "
        "a smartphone might have: Display = 6.2 inch AMOLED, RAM = 8GB, 5G = Yes, OS = Android 14. "
        "Since specifications are structured (not free text), TF-IDF is not the right tool for "
        "comparing them. Instead, the system uses a simpler key-value matching approach."
    )
    add_text(doc, "How it works:", bold=True)
    add_text(doc,
        "The system takes all specification keys from both products and creates a combined list "
        "of all unique keys. Then, for each key, it checks whether both products have the same "
        "value for that key. The similarity score is the number of matching key-value pairs "
        "divided by the total number of unique keys."
    )
    add_text(doc,
        "For example, comparing Samsung Galaxy S24 (5G = Yes, OS = Android 14, RAM = 8GB) with "
        "OnePlus 12 (5G = Yes, OS = Android 14, RAM = 12GB): The keys 5G and OS have matching "
        "values, but RAM does not. If there are 10 unique keys total and 4 match exactly, the "
        "similarity score would be 4 divided by 10 = 0.4."
    )

    # 10.7
    add_heading(doc, "10.7 Price Similarity", 2)
    add_text(doc,
        "The advanced engine calculates price similarity differently from the simple scorer. "
        "It considers the entire price range across all products in the database, not just "
        "the source product's price."
    )
    add_text(doc,
        "The formula is: 1 minus (the absolute price difference divided by the total price range "
        "in the database). The total price range is the most expensive product's price minus the "
        "cheapest product's price."
    )
    add_text(doc,
        "For example, if the cheapest product costs Rs 3,500 (Anker charger) and the most expensive "
        "costs Rs 235,000 (MacBook Pro), the price range is Rs 231,500. Comparing Samsung Galaxy S24 "
        "(Rs 85,000) with OnePlus 12 (Rs 74,000): the difference is Rs 11,000. The score is "
        "1 minus (11,000 divided by 231,500) = 1 minus 0.048 = 0.952. This is very close to 1.0, "
        "indicating the prices are very similar relative to the full range of products available."
    )

    # 10.8
    add_heading(doc, "10.8 Weighted Scoring in the TF-IDF Engine", 2)
    add_text(doc,
        "The advanced engine combines all five factors using a weighted average. Each factor "
        "produces a score between 0.0 and 1.0, and these are multiplied by their respective "
        "weights before being added together."
    )
    add_table(doc,
        ["Factor", "Weight", "Why This Weight"],
        [
            ["Tags Similarity", "30%", "Tags are the most reliable signal because they are manually curated keywords describing core product features"],
            ["Name Similarity", "20%", "Product names contain brand and model information, useful but can sometimes be misleading"],
            ["Description Similarity", "20%", "Descriptions contain detailed feature text, good for NLP analysis but may include marketing language"],
            ["Specification Similarity", "20%", "Structured key-value pairs are very reliable for exact feature matching"],
            ["Price Similarity", "10%", "Price indicates market segment but alone does not determine product similarity, so it has the lowest weight"],
        ]
    )
    add_text(doc,
        "The final score is calculated as: (tag score multiplied by 0.30) plus (name score "
        "multiplied by 0.20) plus (description score multiplied by 0.20) plus (specification "
        "score multiplied by 0.20) plus (price score multiplied by 0.10). The result is a value "
        "between 0.0 and 1.0, where higher means more similar."
    )

    doc.add_page_break()

    # ── 11. Display ──
    add_heading(doc, "11. How Recommendations are Displayed on the Website", 1)
    add_text(doc,
        "Recommendations are shown on the product detail page, below the main product information. "
        "They appear in a grid layout with up to 4 product cards. Each card contains the following "
        "elements:"
    )
    add_bullet(doc, "A match percentage badge in the top-right corner of the card (e.g., \"69% match\")")
    add_bullet(doc, "The product image")
    add_bullet(doc, "The product name")
    add_bullet(doc, "The product price in Nepali Rupees")
    add_bullet(doc, "A visual progress bar showing the similarity percentage")
    add_bullet(doc, "A \"View Product\" link that takes the user to that product's detail page")

    add_text(doc, "The badges and progress bars are color-coded based on the match score:", bold=True)
    add_table(doc,
        ["Score Range", "Color", "Meaning"],
        [
            ["75% to 100%", "Green", "Highly similar product \u2013 strong recommendation"],
            ["45% to 74%", "Yellow", "Moderately similar product \u2013 worth considering"],
            ["0% to 44%", "Red", "Low similarity \u2013 weak recommendation"],
        ]
    )
    add_text(doc,
        "This color coding helps users quickly identify the most relevant recommendations. "
        "A user can glance at the badge colors and immediately focus on the green-badged products "
        "for the strongest matches."
    )

    # ── 12. Complete Flow ──
    add_heading(doc, "12. Complete Flow \u2013 From User Click to Recommendation Display", 1)

    steps = [
        ("Step 1 \u2013 User Action",
         "The user clicks on a product, for example \"Samsung Galaxy S24\". The browser sends "
         "a request to the server for the URL /product/5/ (where 5 is the product ID)."),
        ("Step 2 \u2013 URL Routing",
         "Django's URL configuration matches this URL pattern and directs the request to "
         "the ProductDetailView class."),
        ("Step 3 \u2013 Fetch Product Data",
         "The view fetches the Samsung Galaxy S24 product record from the SQLite database, "
         "including all its fields: name, price, category, tags, description, and image."),
        ("Step 4 \u2013 Extract and Parse Tags",
         "The product's tags string \"samsung, android, snapdragon, 5g, amoled, flagship, smartphone, galaxy\" "
         "is split by commas and converted into a set of 8 lowercase tag values."),
        ("Step 5 \u2013 Select Candidates",
         "The system queries the database for all products that are either in the same category "
         "(Smartphones) or have any overlapping tag. The current product is excluded. "
         "This might return 6-10 candidate products."),
        ("Step 6 \u2013 Score Each Candidate",
         "For each candidate, the compute_match_score function calculates a score out of 100 "
         "based on tag matching (50 pts), same category (20 pts), price proximity (20 pts), "
         "and name overlap (10 pts)."),
        ("Step 7 \u2013 Sort and Select Top 4",
         "All candidates are sorted by their scores in descending order (highest first). "
         "The top 4 are selected as the final recommendations."),
        ("Step 8 \u2013 Render the Page",
         "The product information and the list of 4 recommended products (with their scores) "
         "are passed to the HTML template. The template renders the product detail at the top "
         "and the recommendation cards at the bottom."),
        ("Step 9 \u2013 User Sees Recommendations",
         "The user sees the product page with 4 recommended products displayed in a grid, "
         "each showing a color-coded match percentage badge, product image, name, price, "
         "and a visual progress bar. The user can click any recommendation to view that product, "
         "which triggers the same process again for the new product."),
    ]

    for title, desc in steps:
        add_text(doc, title, bold=True, size=12)
        add_text(doc, desc)

    doc.add_page_break()

    # ── 13. Comparison ──
    add_heading(doc, "13. Comparison of Both Implementations", 1)
    add_table(doc,
        ["Aspect", "views.py (Simple Scorer)", "recommendation.py (TF-IDF Engine)"],
        [
            ["Technique", "Set intersection and simple arithmetic", "TF-IDF vectorization and Cosine Similarity"],
            ["Number of Factors", "4 (tags, category, price, name)", "5 (tags, name, description, specs, price)"],
            ["Score Output", "0 to 100 (whole number)", "0.0 to 1.0 (decimal)"],
            ["External Libraries", "None (pure Django)", "Requires scikit-learn"],
            ["Candidate Pool", "Pre-filtered by category and tags", "All products in database"],
            ["Text Analysis", "Simple word and tag overlap counting", "NLP-based TF-IDF with Cosine Similarity"],
            ["Speed", "Faster (fewer candidates, simpler math)", "Slower (more candidates, vector operations)"],
            ["Accuracy", "Good for basic similarity matching", "Better for nuanced text-based similarity"],
            ["Currently Active", "Yes \u2013 used on the live website", "Available in codebase but not called by views"],
        ]
    )

    # ── 14. Strengths ──
    add_heading(doc, "14. Strengths of the Recommendation System", 1)
    add_bullet(doc, "Solves the cold-start problem \u2013 works immediately for new users without any history")
    add_bullet(doc, "Transparent scoring \u2013 every recommendation can be explained by showing which factors contributed")
    add_bullet(doc, "Efficient candidate filtering \u2013 does not compare against every product, only relevant ones")
    add_bullet(doc, "Multi-factor scoring \u2013 considers tags, category, price, and name (not just one attribute)")
    add_bullet(doc, "Visual feedback \u2013 color-coded badges and progress bars make match quality instantly visible")
    add_bullet(doc, "Two implementations \u2013 demonstrates both simple arithmetic and advanced NLP approaches")
    add_bullet(doc, "No external API dependency \u2013 all computation happens locally on the server")
    add_bullet(doc, "Lightweight \u2013 does not require a separate recommendation service or complex infrastructure")

    # ── 15. Limitations ──
    add_heading(doc, "15. Limitations of the Recommendation System", 1)
    add_bullet(doc, "Content-based only \u2013 cannot learn from user behavior, purchase patterns, or ratings")
    add_bullet(doc, "Tag quality dependency \u2013 recommendation accuracy depends on how well products are tagged")
    add_bullet(doc, "Exact string matching for specifications \u2013 \"8GB\" and \"8 GB\" would not match")
    add_bullet(doc, "No user personalization \u2013 all users seeing the same product get the same recommendations")
    add_bullet(doc, "Limited to top 4 \u2013 some good matches beyond the top 4 are not shown")
    add_bullet(doc, "No feedback loop \u2013 the system does not learn from whether users click on recommendations")
    add_bullet(doc, "Category bias \u2013 same-category products always get a 20-point advantage")

    doc.add_page_break()

    # ── 16. Viva Q&A ──
    add_heading(doc, "16. Viva Questions and Answers", 1)
    add_text(doc, "Below are common questions an examiner may ask about the recommendation system, "
             "along with suggested answers.", italic=True)

    qa = [
        ("Q1: What type of recommendation system did you use and why?",
         "I used content-based filtering. It analyzes product attributes such as tags, name, "
         "description, specifications, and price to find similar products. I chose this approach "
         "over collaborative filtering because content-based filtering does not require user "
         "purchase history. It works from day one even for brand new users, which solves the "
         "cold-start problem. Since TechKart is an academic project with a limited user base, "
         "collaborative filtering would not have enough data to produce meaningful recommendations."),

        ("Q2: What is TF-IDF? Explain in simple terms.",
         "TF-IDF stands for Term Frequency \u2013 Inverse Document Frequency. It is a way to convert "
         "text into numbers that represent how important each word is. Term Frequency counts how "
         "often a word appears in a single document. Inverse Document Frequency checks how rare "
         "that word is across all documents. When you multiply TF and IDF together, you get a "
         "high score for words that are frequent in one document but rare overall. For example, "
         "the word \"samsung\" gets a high TF-IDF score for Samsung products because it is distinctive, "
         "while the word \"smartphone\" gets a low score because it appears in many products."),

        ("Q3: What is Cosine Similarity? Why not use Euclidean distance?",
         "Cosine Similarity measures the angle between two numerical vectors. After TF-IDF converts "
         "product text into vectors, Cosine Similarity tells us how similar the direction of these "
         "vectors are. A score of 1.0 means identical, and 0.0 means completely different. I chose "
         "Cosine Similarity over Euclidean distance because cosine measures direction, not magnitude. "
         "This means a product with a long description and a product with a short description about "
         "the same topic will still have a high similarity score, whereas Euclidean distance would "
         "incorrectly say they are far apart because of the length difference."),

        ("Q4: How does your scoring system work? Walk me through it.",
         "The active scoring system evaluates each candidate product across four factors. Tag "
         "Matching contributes up to 50 points by calculating the proportion of shared tags. Same "
         "Category gives 20 points if both products are in the same category. Price Proximity "
         "contributes up to 20 points based on how close the prices are. Name Word Overlap gives up "
         "to 10 points for shared meaningful words in product names. The total is capped at 100 "
         "points. The top 4 scoring candidates are displayed as recommendations."),

        ("Q5: What is the cold-start problem?",
         "The cold-start problem occurs when a new user joins a platform with no purchase history, "
         "no ratings, and no browsing data. Collaborative filtering systems cannot make recommendations "
         "for such users because they rely on historical interaction data to find patterns. My "
         "content-based system completely avoids this problem because it only analyzes product "
         "attributes. Even the very first visitor to TechKart sees relevant recommendations "
         "based on the product they are viewing."),

        ("Q6: Why did you give tags the highest weight (50 points / 30%)?",
         "Tags are manually curated keywords that best describe a product's core features. Unlike "
         "descriptions which may contain marketing language, or names which may not be descriptive, "
         "tags are specifically chosen to capture what makes a product unique. For example, tags like "
         "\"5g\", \"snapdragon\", \"amoled\" directly describe technical features. Two products sharing "
         "many tags are very likely to be genuinely similar, making tags the most reliable signal "
         "for the recommendation system."),

        ("Q7: What are the limitations of your recommendation system?",
         "The main limitations are: it only uses content-based filtering, so it cannot learn from "
         "user behavior or purchase patterns. The specification comparison uses exact string matching, "
         "so minor formatting differences cause mismatches. There is no user personalization - all "
         "users viewing the same product see identical recommendations. The system does not have a "
         "feedback loop to learn from whether users actually click on recommendations. And same-category "
         "products always have a 20-point advantage, which creates some category bias."),

        ("Q8: How would you improve the recommendation system in the future?",
         "I would implement a hybrid approach that combines content-based filtering with collaborative "
         "filtering once enough user data is collected. I would add user ratings and reviews as "
         "additional signals for better recommendations. I would use word embeddings like Word2Vec "
         "instead of TF-IDF for better semantic understanding of product text. I would add fuzzy "
         "matching for specifications to handle formatting differences. And I would implement "
         "session-based recommendations that consider what products the user browsed during their "
         "current visit."),

        ("Q9: Why do you have two implementations?",
         "The views.py implementation is a simpler, faster approach that uses tag set intersection, "
         "category checking, price comparison, and name overlap. It is actively used on the website "
         "because it is fast and has no external library dependencies. The recommendation.py file "
         "contains a more sophisticated approach using scikit-learn's TF-IDF and Cosine Similarity. "
         "Having both demonstrates my understanding of simple and advanced approaches. The TF-IDF "
         "engine can be activated as a drop-in replacement when needed."),

        ("Q10: What is scikit-learn and why did you use it?",
         "scikit-learn is a popular open-source machine learning library for Python. It provides "
         "ready-to-use implementations of many algorithms including TF-IDF vectorization and Cosine "
         "Similarity. I used it because it provides well-tested, optimized implementations that "
         "handle edge cases correctly. Specifically, I used TfidfVectorizer to convert product text "
         "into numerical vectors and cosine_similarity to measure how similar two product vectors are."),
    ]

    for question, answer in qa:
        add_text(doc, question, bold=True, size=12)
        add_text(doc, answer, spacing=10)

    # Save
    path = "/home/user/PYTHON_All_IN_ONE/techkart/TechKart_Recommendation_System_Details.docx"
    doc.save(path)
    print(f"Document saved to: {path}")


if __name__ == "__main__":
    create_document()
