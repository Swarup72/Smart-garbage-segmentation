import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and render total page count
    and page headers/footers.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        # Page 1: Cover Page (no header or footer)
        if self._pageNumber == 1:
            return

        # Header (Pages 2+)
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#2e7d32"))
        self.drawString(54, 745, "SMART RECYCLING ASSISTANT — ARCHITECTURE & MERN MIGRATION")
        self.setStrokeColor(colors.HexColor("#e0e0e0"))
        self.setLineWidth(0.5)
        self.line(54, 737, 558, 737)

        # Footer (Pages 2+)
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#757575"))
        self.drawRightString(558, 40, f"Page {self._pageNumber} of {page_count}")
        self.drawString(54, 40, "Confidential — Smart Recycling System Architecture Guide")
        self.setStrokeColor(colors.HexColor("#e0e0e0"))
        self.setLineWidth(0.5)
        self.line(54, 52, 558, 52)


def build_pdf(filename="Smart_Recycling_Assistant_MERN_Architecture.pdf"):
    # Target 6 pages precisely by designing spacing and pagebreaks
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=72,
        bottomMargin=72
    )

    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=28,
        leading=34,
        textColor=colors.HexColor("#1b5e20"),
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=14,
        leading=20,
        textColor=colors.HexColor("#37474f"),
        spaceAfter=30
    )
    
    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#1b5e20"),
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#2e7d32"),
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14.5,
        textColor=colors.HexColor("#212121"),
        spaceAfter=8
    )

    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#212121"),
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#263238"),
        backColor=colors.HexColor("#eceff1"),
        borderColor=colors.HexColor("#cfd8dc"),
        borderWidth=0.5,
        borderPadding=6,
        spaceBefore=6,
        spaceAfter=6
    )

    story = []

    # ================= PAGE 1: COVER PAGE =================
    story.append(Spacer(1, 100))
    # Elegant top accents
    cover_tag_style = ParagraphStyle(
        'CoverTag',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=colors.white,
        backColor=colors.HexColor("#2e7d32"),
        borderPadding=5,
        spaceAfter=25
    )
    
    story.append(Paragraph("SYSTEM DESIGN & ARCHITECTURE GUIDE", cover_tag_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Smart Recycling Assistant", title_style))
    story.append(Paragraph(
        "A Comprehensive Strategy for Migrating to the MERN Stack (MongoDB, Express, React, Node.js) with Integrated PyTorch/YOLOv8 AI Inference and Community features.",
        subtitle_style
    ))
    
    story.append(Spacer(1, 180))
    
    meta_style = ParagraphStyle(
        'CoverMeta',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#455a64")
    )
    story.append(Paragraph("Prepared For: Smart Recycling Engineering Team", meta_style))
    story.append(Paragraph("Subject: Backend Stack Transition and Feature Extensions", meta_style))
    story.append(Paragraph("Date: July 2026", meta_style))
    story.append(Paragraph("Version: 1.0.0 (Draft)", meta_style))
    story.append(PageBreak())

    # ================= PAGE 2: EXECUTIVE SUMMARY & CURRENT STACK =================
    story.append(Paragraph("1. Executive Summary & Current Stack", h1_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "This guide outlines the technical specifications for transitioning the <b>Smart Recycling Assistant</b> backend from its current Python/FastAPI codebase to a modern, consolidated <b>MERN (MongoDB, Express.js, React, Node.js)</b> stack. Consolidating the user management, database interactions, rewards engine, and community elements into Javascript streamlines the codebase, unifies our engineering skillsets, and scales database management via a document model.",
        body_style
    ))
    story.append(Paragraph(
        "Our primary challenge is maintaining our deep learning models (<b>EfficientNet-B2</b> for classification and <b>YOLOv8m-seg</b> for multi-item segmentation) without dropping inference performance. This document proposes a microservices-based hybrid architecture, detailed database migrations, and three new features to expand user engagement.",
        body_style
    ))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Current Architecture Breakdown", h2_style))
    story.append(Paragraph(
        "Currently, the system is divided into two distinct components:",
        body_style
    ))
    
    # Simple Table for current stack
    current_stack_data = [
        [Paragraph("<b>Layer</b>", body_style), Paragraph("<b>Technology</b>", body_style), Paragraph("<b>Key Responsibilities</b>", body_style)],
        [Paragraph("Frontend", body_style), Paragraph("React + Vite + Vanilla CSS", body_style), Paragraph("User interface, dashboard views, camera upload, interactive maps.", body_style)],
        [Paragraph("Backend", body_style), Paragraph("FastAPI (Python) + SQLite", body_style), Paragraph("User endpoints, leaderboard logic, campaign stats, and SQLite database storage.", body_style)],
        [Paragraph("AI / Inference", body_style), Paragraph("PyTorch & Ultralytics YOLOv8", body_style), Paragraph("Loads <i>best.pt</i> and <i>yolov8_waste_seg.pt</i> at startup to handle classification and segmentation.", body_style)]
    ]
    t_current = Table(current_stack_data, colWidths=[1.2*inch, 2*inch, 3.8*inch])
    t_current.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8f5e9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#c8e6c9")),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_current)
    story.append(Spacer(1, 15))
    story.append(Paragraph("Strengths & Limitations of Current Setup", h2_style))
    story.append(Paragraph("• <b>Strengths:</b> FastAPI has fast request handling, auto-generated OpenAPI documentation, and native compatibility with PyTorch/Ultralytics scripts (no inter-process communication overhead).", bullet_style))
    story.append(Paragraph("• <b>Limitations:</b> SQLite lacks horizontal scalability, multi-user concurrency locks are common, and writing models in relational SQL tables requires complex schemas for nested records like user histories and streaks. Additionally, maintaining two distinct backend logic engines (Javascript for frontend, Python for API/database) doubles the tech surface area.", bullet_style))
    story.append(PageBreak())

    # ================= PAGE 3: MERN STACK ARCHITECTURE DESIGN =================
    story.append(Paragraph("2. MERN Stack Architecture Design", h1_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "Migrating to the <b>MERN Stack</b> means Node.js and Express.js handle web API endpoints, session authentication, and database updates, while MongoDB serves as the database. Below is the blueprint of the transitioned architecture.",
        body_style
    ))
    
    story.append(Paragraph("Database Model Mapping (SQL vs. MongoDB NoSQL)", h2_style))
    story.append(Paragraph(
        "Instead of joining tables in SQL (User, ScanHistory, Campaign), MongoDB uses document-based collections. This allows embedding structured data (like streak records, badges, or localized coordinate summaries) directly inside the User document, drastically reducing database joins and queries.",
        body_style
    ))
    
    # Table mapping SQL to MongoDB
    schema_mapping_data = [
        [Paragraph("<b>SQL Table</b>", body_style), Paragraph("<b>MongoDB Collection</b>", body_style), Paragraph("<b>Mongoose Schema Structure / Changes</b>", body_style)],
        [
            Paragraph("users", body_style),
            Paragraph("users", body_style),
            Paragraph("Embedded arrays for badges (e.g. <code>['green_champ', 'zero_waste']</code>) and streak logs. Integrates eco-points, waste weight, and CO2 stats as sub-fields.", body_style)
        ],
        [
            Paragraph("scan_history", body_style),
            Paragraph("scanhistories", body_style),
            Paragraph("Keeps reference to User ID. Houses classification classes, items count, and exact segmented coordinate masks as flexible sub-documents.", body_style)
        ],
        [
            Paragraph("campaigns", body_style),
            Paragraph("campaigns", body_style),
            Paragraph("Maintains dynamic NGO campaign info: title, goal, collected amount, participants, and status with automatic indexing for rapid reads.", body_style)
        ]
    ]
    t_schema = Table(schema_mapping_data, colWidths=[1.2*inch, 1.8*inch, 4*inch])
    t_schema.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e3f2fd")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#bbdefb")),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_schema)
    
    story.append(Spacer(1, 10))
    story.append(Paragraph("Mongoose Schema Code Implementation", h2_style))
    story.append(Paragraph(
        "Here is the Express/Mongoose representation of our primary <b>User Schema</b>, highlighting embedded structures:",
        body_style
    ))
    
    user_schema_code = """const mongoose = require('mongoose');

const UserSchema = new mongoose.Schema({
  name: { type: String, required: true },
  email: { type: String, unique: true, required: true },
  role: { type: String, enum: ['Citizen', 'Recycler', 'NGO', 'Admin'], default: 'Citizen' },
  location: { type: String, default: 'City Center' },
  ecoPoints: { type: Number, default: 0 },
  totalWasteKg: { type: Number, default: 0.0 },
  totalCo2Saved: { type: Number, default: 0.0 },
  treesSaved: { type: Number, default: 0.0 },
  currentStreak: { type: Number, default: 0 },
  badges: [{ id: String, name: String, color: String, icon: String }]
}, { timestamps: true });

module.exports = mongoose.model('User', UserSchema);"""
    
    story.append(Paragraph(user_schema_code.replace("\n", "<br/>").replace(" ", "&nbsp;"), code_style))
    story.append(PageBreak())

    # ================= PAGE 4: MACHINE LEARNING INTEGRATION IN MERN =================
    story.append(Paragraph("3. Machine Learning Integration in MERN", h1_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "Node.js is notoriously unsuited for heavy CPU-bound mathematical operations (such as running PyTorch tensor operations for PyTorch/EfficientNet or YOLOv8). To integrate the AI components with Node.js, we have two primary options.",
        body_style
    ))
    
    story.append(Paragraph("Option A: AI Microservice Architecture (Recommended)", h2_style))
    story.append(Paragraph(
        "In this setup, we keep the ML inference logic in a lightweight **Python/FastAPI microservice** that exposes `/classify` and `/segment` REST endpoints. The Node.js Express server acts as the central gateway. When the React frontend uploads an image, the Express server receives the request, forwards the image bytes to the Python microservice, parses the returned class/segmentation coordinates, performs user reward updates in MongoDB, and replies to the client.",
        body_style
    ))
    story.append(Paragraph(
        "<b>Why this is recommended:</b> Isolates the PyTorch runtime (which requires C++ CUDA/MPS dependencies) from Node.js, ensures Express remains responsive to user request-response loops, and follows microservice best practices.",
        body_style
    ))
    
    # ASCII Architecture Diagram represented in ReportLab format
    diag_data = [
        [Paragraph("<b>React Client</b>", body_style), Paragraph("<b>Node.js Express Gateway</b>", body_style), Paragraph("<b>Python ML Microservice</b>", body_style)],
        [
            Paragraph("Sends Image Upload<br/>(Classify / Segment)", body_style),
            Paragraph("1. Authenticates User<br/>2. Forwards multipart image", body_style),
            Paragraph("1. Loads models on startup<br/>2. Computes inference via PyTorch/YOLO", body_style)
        ],
        [
            Paragraph("Renders bounding boxes / rewards", body_style),
            Paragraph("4. Saves record to MongoDB<br/>5. Responds with JSON payload", body_style),
            Paragraph("3. Returns predictions, masks & labels (JSON)", body_style)
        ]
    ]
    t_diag = Table(diag_data, colWidths=[2.3*inch, 2.3*inch, 2.4*inch])
    t_diag.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#eceff1")),
        ('GRID', (0,0), (-1,-1), 1, colors.HexColor("#b0bec5")),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_diag)
    
    story.append(Spacer(1, 15))
    story.append(Paragraph("Option B: Native ONNX Runtime in Node.js", h2_style))
    story.append(Paragraph(
        "Alternatively, we export the EfficientNet and YOLOv8 models into the **ONNX (Open Neural Network Exchange)** format. We can then use the `onnxruntime-node` NPM package to run the model directly inside Node.js.",
        body_style
    ))
    story.append(Paragraph(
        "<b>Pros:</b> Removes Python dependency entirely, simplifies hosting into a single Express deployment. <br/>"
        "<b>Cons:</b> Node.js developers must write custom image pre-processing scripts (resizing, normalisation, channel transposition) and post-processing scripts (Non-Maximum Suppression for YOLO segmentation) in Javascript, which is highly error-prone and slow compared to OpenCV/PyTorch bindings.",
        body_style
    ))
    story.append(PageBreak())

    # ================= PAGE 5: COMPLETE END-TO-END WORKFLOW =================
    story.append(Paragraph("4. Complete End-to-End Workflow", h1_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "Below is the exact execution timeline and data-flow map showing what happens when a citizen uploads a photo to segment multiple recyclable items in the system:",
        body_style
    ))

    # Sequential timeline steps
    steps = [
        ("Step 1: Image Capture", "The user opens the camera in the React App and snaps a picture of mixed waste. The React app packages the image file in a <code>FormData</code> object."),
        ("Step 2: Express Intake", "The React client makes a <code>POST</code> request to <code>http://localhost:5000/api/scans/segment</code>. The Express server uploads the file temporarily using <code>multer</code> and validates user session credentials."),
        ("Step 3: Microservice Dispatch", "Express uses the <code>axios</code> package to stream the image binary to the Python ML Microservice via <code>POST http://localhost:8000/segment</code>."),
        ("Step 4: Deep Learning Inference", "The Python microservice receives the image. The YOLOv8m-seg model identifies all bounding boxes, polygon masks, classes (plastic, glass, paper, etc.), and assigns a confidence score. It creates an annotated image with colored overlays (converted to base64) and returns the JSON metadata."),
        ("Step 5: Database Persistence", "The Python microservice returns the details to Express. Express calculates eco-points earned, saves a new record to the <code>scanhistories</code> collection, updates the <code>User</code> collection with the new total eco-points, waste weight, and streak stats, and returns the base64 annotated image and guidelines to the React frontend."),
        ("Step 6: User Display", "The React frontend receives the payload. It displays the annotated image, showcases the items found, increments the user's score with a micro-animation, and unlocks any relevant achievement badges.")
    ]

    for title, desc in steps:
        p_text = f"<b>{title}</b><br/>{desc}"
        story.append(Paragraph(p_text, bullet_style))
        story.append(Spacer(1, 5))

    story.append(Spacer(1, 10))
    story.append(Paragraph("Express route configuration for AI scan:", h2_style))
    
    express_route_code = """const express = require('express');
const router = express.Router();
const multer = require('multer');
const axios = require('axios');
const User = require('../models/User');
const Scan = require('../models/Scan');
const upload = multer({ dest: 'uploads/' });

router.post('/segment', upload.single('image'), async (req, res) => {
  try {
    const formData = new FormData();
    formData.append('file', fs.createReadStream(req.file.path));
    
    // Call Python ML Microservice
    const aiResponse = await axios.post('http://localhost:8000/segment', formData);
    
    // Update User Score & Log Scan in MongoDB...
    // res.json(aiResponse.data);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});"""
    
    story.append(Paragraph(express_route_code.replace("\n", "<br/>").replace(" ", "&nbsp;"), code_style))
    story.append(PageBreak())

    # ================= PAGE 6: PROPOSED SIMPLE FEATURES =================
    story.append(Paragraph("5. Proposed Simple Features", h1_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "To enhance the application while migrating to the MERN stack, we propose introducing three lightweight features that integrate seamlessly into the document database model.",
        body_style
    ))
    
    story.append(Paragraph("Feature 1: Community Impact Feed & Leaderboards", h2_style))
    story.append(Paragraph(
        "A social feed where citizens see local updates (e.g., <i>'Alex just recycled 3 glass bottles and earned 36 points!'</i>). It includes a global and regional leaderboard.",
        body_style
    ))
    story.append(Paragraph(
        "• <b>MERN Stack Contribution:</b> Express registers a new endpoint <code>GET /api/community/feed</code>. MongoDB fetches records from the <code>scanhistories</code> collection, populating them with user profiles to output a list of recent events.",
        bullet_style
    ))
    
    story.append(Paragraph("Feature 2: Smart Waste-Pickup Notification Center", h2_style))
    story.append(Paragraph(
        "Notifies users in real-time when the municipal recycling truck is nearby or when a community-wide NGO campaign reaches 90% of its goal, urging them to contribute.",
        body_style
    ))
    story.append(Paragraph(
        "• <b>MERN Stack Contribution:</b> A <code>notifications</code> collection in MongoDB records user notifications. Node.js can use <code>socket.io</code> to trigger push alerts directly to the active React client.",
        bullet_style
    ))

    story.append(Paragraph("Feature 3: Waste-Category Map Filters", h2_style))
    story.append(Paragraph(
        "Allows citizens to toggle categories (e.g., E-waste, Glass, Compost) on the Google Maps tracker, rendering only centers configured to accept those classes.",
        body_style
    ))
    story.append(Paragraph(
        "• <b>MERN Stack Contribution:</b> Enhance the recycling center data objects in MongoDB with a <code>supportedCategories</code> array. The Express endpoint <code>GET /api/centers?category=e-waste</code> performs a simple database query using MongoDB's index array query capabilities:",
        bullet_style
    ))
    
    mongo_query_code = """// MongoDB Query inside Express route
const centers = await RecyclingCenter.find({
  supportedCategories: req.query.category 
});"""
    story.append(Paragraph(mongo_query_code.replace("\n", "<br/>").replace(" ", "&nbsp;"), code_style))

    story.append(Spacer(1, 20))
    
    # Conclusion Box
    conclusion_style = ParagraphStyle(
        'ConclusionBox',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#1b5e20"),
        backColor=colors.HexColor("#e8f5e9"),
        borderPadding=10,
        borderWidth=0.5,
        borderColor=colors.HexColor("#81c784")
    )
    story.append(Paragraph(
        "<b>Next Steps:</b> Spin up a Docker Compose cluster holding the MongoDB server, Node.js container, and the FastAPI service. This ensures configuration consistency across development, staging, and production environments.",
        conclusion_style
    ))

    # Build the document
    doc.build(story, canvasmaker=NumberedCanvas)


if __name__ == "__main__":
    build_pdf()
