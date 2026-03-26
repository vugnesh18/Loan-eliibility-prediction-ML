from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color definitions
PURPLE = RGBColor(102, 126, 234)
PINK = RGBColor(231, 60, 126)
TEAL = RGBColor(0, 184, 148)
WHITE = RGBColor(255, 255, 255)
DARK_GRAY = RGBColor(51, 51, 51)
LIGHT_GRAY = RGBColor(248, 249, 250)

def add_gradient_background(slide, color1, color2):
    """Add gradient background to slide"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color1

def add_title_box(slide, text, left, top, width, height, font_size=44, bold=True, color=WHITE):
    """Add a title text box"""
    textbox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = textbox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = "Segoe UI"
    p.alignment = PP_ALIGN.CENTER
    return textbox

def add_body_text(slide, text, left, top, width, height, font_size=18, color=DARK_GRAY, align=PP_ALIGN.LEFT):
    """Add body text"""
    textbox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = textbox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.name = "Segoe UI"
    p.alignment = align
    return textbox

def add_bullet_points(slide, items, left, top, width, height, font_size=16, color=DARK_GRAY):
    """Add bullet points"""
    textbox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = textbox.text_frame
    tf.word_wrap = True
    
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = "• " + item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = "Segoe UI"
        p.space_after = Pt(12)
    return textbox

def add_shape_with_text(slide, shape_type, left, top, width, height, text, fill_color, text_color=WHITE):
    """Add a shape with text"""
    shape = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = text_color
    p.font.name = "Segoe UI"
    p.alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    return shape

# ============ SLIDE 1: TITLE SLIDE ============
slide_layout = prs.slide_layouts[6]  # Blank layout
slide1 = prs.slides.add_slide(slide_layout)

# Purple gradient background
background = slide1.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = PURPLE

# Add decorative shapes
shape1 = slide1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(-2), Inches(-2), Inches(6), Inches(6))
shape1.fill.solid()
shape1.fill.fore_color.rgb = RGBColor(120, 140, 240)
shape1.line.fill.background()
shape1.rotation = 45

shape2 = slide1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10), Inches(4), Inches(5), Inches(5))
shape2.fill.solid()
shape2.fill.fore_color.rgb = RGBColor(231, 60, 126)
shape2.line.fill.background()
shape2.rotation = -30

# Main title
title_box = add_title_box(slide1, "Loan Eligibility Prediction System", 1.5, 2.5, 10.333, 1.5, font_size=54, color=WHITE)

# Subtitle
subtitle_box = add_title_box(slide1, "Machine Learning Based Approach", 1.5, 4, 10.333, 0.8, font_size=28, bold=False, color=WHITE)

# Student info box
info_box = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3), Inches(5.2), Inches(7.333), Inches(1.5))
info_box.fill.solid()
info_box.fill.fore_color.rgb = WHITE
info_box.fill.fore_color.brightness = 0.1
info_box.line.fill.background()

info_text = slide1.shapes.add_textbox(Inches(3), Inches(5.4), Inches(7.333), Inches(1.2))
tf = info_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Student Name\nDepartment of Computer Science\n[College Name]\nMarch 2026"
p.font.size = Pt(16)
p.font.color.rgb = DARK_GRAY
p.font.name = "Segoe UI"
p.alignment = PP_ALIGN.CENTER
p.line_spacing = 1.5

# ============ SLIDE 2: INTRODUCTION ============
slide2 = prs.slides.add_slide(slide_layout)

# White background with purple accent
background = slide2.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

# Purple sidebar
sidebar = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.3), Inches(7.5))
sidebar.fill.solid()
sidebar.fill.fore_color.rgb = PURPLE
sidebar.line.fill.background()

# Title
add_title_box(slide2, "Introduction & Problem Statement", 0.8, 0.5, 12, 1, font_size=40, color=PURPLE)

# Problem Statement section
prob_title = slide2.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(12), Inches(0.5))
tf = prob_title.text_frame
p = tf.paragraphs[0]
p.text = "Problem Statement"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = PINK
p.font.name = "Segoe UI"

prob_points = [
    "Banks receive thousands of loan applications daily",
    "Manual verification is time-consuming and error-prone",
    "Need for automated, accurate loan approval system",
    "Human bias can affect decision-making process"
]
add_bullet_points(slide2, prob_points, 0.8, 2.4, 5.5, 3, font_size=16)

# Objective section
obj_title = slide2.shapes.add_textbox(Inches(7), Inches(1.8), Inches(6), Inches(0.5))
tf = obj_title.text_frame
p = tf.paragraphs[0]
p.text = "Project Objectives"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = TEAL
p.font.name = "Segoe UI"

obj_points = [
    "Build an ML model to predict loan eligibility",
    "Reduce processing time significantly",
    "Minimize human bias in decisions",
    "Help banks make data-driven decisions",
    "Create user-friendly web interface"
]
add_bullet_points(slide2, obj_points, 7, 2.4, 5.5, 3.5, font_size=16)

# Decorative element
deco_box = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.8), Inches(11.7), Inches(1.3))
deco_box.fill.solid()
deco_box.fill.fore_color.rgb = LIGHT_GRAY
deco_box.line.fill.background()

deco_text = slide2.shapes.add_textbox(Inches(1), Inches(6), Inches(11.3), Inches(1))
tf = deco_text.text_frame
p = tf.paragraphs[0]
p.text = "💡 This project aims to revolutionize the loan approval process using AI and Machine Learning"
p.font.size = Pt(16)
p.font.color.rgb = DARK_GRAY
p.font.name = "Segoe UI"
p.alignment = PP_ALIGN.CENTER

# ============ SLIDE 3: DATASET ============
slide3 = prs.slides.add_slide(slide_layout)

background = slide3.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

# Title
add_title_box(slide3, "Dataset Overview", 0.5, 0.4, 12.333, 1, font_size=40, color=PURPLE)

# Dataset info box
info_box = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.5), Inches(5.5), Inches(2))
info_box.fill.solid()
info_box.fill.fore_color.rgb = RGBColor(102, 126, 234)
info_box.line.fill.background()

info_content = slide3.shapes.add_textbox(Inches(0.7), Inches(1.7), Inches(5.1), Inches(1.6))
tf = info_content.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Dataset Statistics"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"

p2 = tf.add_paragraph()
p2.text = "\nTotal Samples: 1000"
p2.font.size = Pt(16)
p2.font.color.rgb = WHITE
p2.font.name = "Segoe UI"

p3 = tf.add_paragraph()
p3.text = "Features: 11"
p3.font.size = Pt(16)
p3.font.color.rgb = WHITE
p3.font.name = "Segoe UI"

p4 = tf.add_paragraph()
p4.text = "Target: Loan_Status"
p4.font.size = Pt(16)
p4.font.color.rgb = WHITE
p4.font.name = "Segoe UI"

# Distribution box
dist_box = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.5), Inches(1.5), Inches(6.333), Inches(2))
dist_box.fill.solid()
dist_box.fill.fore_color.rgb = TEAL
dist_box.line.fill.background()

dist_content = slide3.shapes.add_textbox(Inches(6.7), Inches(1.7), Inches(5.933), Inches(1.6))
tf = dist_content.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Class Distribution"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"

p2 = tf.add_paragraph()
p2.text = "\nApproved: 831 (83.1%)"
p2.font.size = Pt(18)
p2.font.color.rgb = WHITE
p2.font.name = "Segoe UI"

p3 = tf.add_paragraph()
p3.text = "Rejected: 169 (16.9%)"
p3.font.size = Pt(18)
p3.font.color.rgb = WHITE
p3.font.name = "Segoe UI"

# Features section
feat_title = slide3.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(12), Inches(0.5))
tf = feat_title.text_frame
p = tf.paragraphs[0]
p.text = "Features Used"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = PINK
p.font.name = "Segoe UI"

# Feature boxes
features = [
    ("Personal", ["Gender", "Married", "Dependents", "Education"], 0.5, PURPLE),
    ("Employment", ["Self_Employed", "Property_Area"], 3.2, RGBColor(231, 60, 126)),
    ("Financial", ["ApplicantIncome", "CoapplicantIncome"], 5.9, TEAL),
    ("Loan Details", ["LoanAmount", "Loan_Term", "Credit_History"], 8.6, RGBColor(253, 121, 168))
]

for title, feats, left, color in features:
    box = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(4.4), Inches(2.5), Inches(2.6))
    box.fill.solid()
    box.fill.fore_color.rgb = color
    box.line.fill.background()
    
    content = slide3.shapes.add_textbox(Inches(left + 0.1), Inches(4.6), Inches(2.3), Inches(2.2))
    tf = content.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.font.name = "Segoe UI"
    
    for feat in feats:
        p2 = tf.add_paragraph()
        p2.text = "• " + feat
        p2.font.size = Pt(12)
        p2.font.color.rgb = WHITE
        p2.font.name = "Segoe UI"
        p2.space_after = Pt(4)

# ============ SLIDE 4: METHODOLOGY ============
slide4 = prs.slides.add_slide(slide_layout)

background = slide4.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

# Title
add_title_box(slide4, "System Architecture & Methodology", 0.5, 0.4, 12.333, 1, font_size=40, color=PURPLE)

# Steps with arrows
steps = [
    ("1", "Data Collection", "Generate synthetic dataset\nwith 1000 samples", PURPLE),
    ("2", "Preprocessing", "Label Encoding\nStandardScaler\nTrain-Test Split", PINK),
    ("3", "Model Training", "Random Forest\nClassifier\nn_estimators=100", TEAL),
    ("4", "Web Interface", "Flask Backend\nHTML/CSS Frontend\nReal-time Predictions", RGBColor(253, 121, 168))
]

for i, (num, title, desc, color) in enumerate(steps):
    left = 0.5 + i * 3.2
    
    # Number circle
    circle = slide4.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left), Inches(1.8), Inches(0.8), Inches(0.8))
    circle.fill.solid()
    circle.fill.fore_color.rgb = color
    circle.line.fill.background()
    
    num_text = slide4.shapes.add_textbox(Inches(left), Inches(1.9), Inches(0.8), Inches(0.6))
    tf = num_text.text_frame
    p = tf.paragraphs[0]
    p.text = num
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Title
    title_box = slide4.shapes.add_textbox(Inches(left - 0.2), Inches(2.8), Inches(2.4), Inches(0.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = color
    p.font.name = "Segoe UI"
    p.alignment = PP_ALIGN.CENTER
    
    # Description box
    desc_box = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left - 0.2), Inches(3.4), Inches(2.4), Inches(1.8))
    desc_box.fill.solid()
    desc_box.fill.fore_color.rgb = LIGHT_GRAY
    desc_box.line.fill.background()
    
    desc_text = slide4.shapes.add_textbox(Inches(left), Inches(3.6), Inches(2), Inches(1.4))
    tf = desc_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = DARK_GRAY
    p.font.name = "Segoe UI"
    p.alignment = PP_ALIGN.CENTER
    
    # Arrow (except for last)
    if i < 3:
        arrow = slide4.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(left + 2.3), Inches(2.4), Inches(0.8), Inches(0.4))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = color
        arrow.line.fill.background()

# Tech Stack section
tech_title = slide4.shapes.add_textbox(Inches(0.5), Inches(5.6), Inches(12), Inches(0.5))
tf = tech_title.text_frame
p = tf.paragraphs[0]
p.text = "Technology Stack"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = PURPLE
p.font.name = "Segoe UI"

tech_items = ["Python", "scikit-learn", "pandas", "NumPy", "Flask", "HTML/CSS", "JavaScript"]
for i, tech in enumerate(tech_items):
    left = 0.5 + i * 1.8
    tech_box = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(6.2), Inches(1.6), Inches(0.6))
    tech_box.fill.solid()
    tech_box.fill.fore_color.rgb = PURPLE if i % 2 == 0 else PINK
    tech_box.line.fill.background()
    
    tech_text = slide4.shapes.add_textbox(Inches(left), Inches(6.3), Inches(1.6), Inches(0.4))
    tf = tech_text.text_frame
    p = tf.paragraphs[0]
    p.text = tech
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

# ============ SLIDE 5: MODEL ============
slide5 = prs.slides.add_slide(slide_layout)

# Gradient background
background = slide5.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = RGBColor(102, 126, 234)

# Title
add_title_box(slide5, "Random Forest Classifier", 0.5, 0.4, 12.333, 1, font_size=44, color=WHITE)

# Why Random Forest section
why_box = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.6), Inches(6), Inches(3.2))
why_box.fill.solid()
why_box.fill.fore_color.rgb = WHITE
why_box.line.fill.background()

why_title = slide5.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(5.6), Inches(0.5))
tf = why_title.text_frame
p = tf.paragraphs[0]
p.text = "Why Random Forest?"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = PURPLE
p.font.name = "Segoe UI"

advantages = [
    "Handles both numerical & categorical data",
    "Reduces overfitting through ensemble learning",
    "Provides feature importance scores",
    "Robust to outliers and noise",
    "Works well with medium-sized datasets"
]
add_bullet_points(slide5, advantages, 0.7, 2.4, 5.6, 2.2, font_size=14)

# Parameters section
param_box = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.6), Inches(6), Inches(2))
param_box.fill.solid()
param_box.fill.fore_color.rgb = TEAL
param_box.line.fill.background()

param_title = slide5.shapes.add_textbox(Inches(7), Inches(1.8), Inches(5.6), Inches(0.5))
tf = param_title.text_frame
p = tf.paragraphs[0]
p.text = "Model Parameters"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"

params = [
    "n_estimators = 100",
    "max_depth = 10",
    "random_state = 42"
]
add_bullet_points(slide5, params, 7, 2.4, 5.6, 1.2, font_size=14, color=WHITE)

# Feature Importance section
feat_box = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(3.9), Inches(6), Inches(1.9))
feat_box.fill.solid()
feat_box.fill.fore_color.rgb = PINK
feat_box.line.fill.background()

feat_title = slide5.shapes.add_textbox(Inches(7), Inches(4.1), Inches(5.6), Inches(0.5))
tf = feat_title.text_frame
p = tf.paragraphs[0]
p.text = "Top Feature Importance"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"

features_imp = [
    "Credit History: 49.2%",
    "Applicant Income: 12.3%",
    "Coapplicant Income: 9.7%",
    "Loan Amount: 9.4%"
]
add_bullet_points(slide5, features_imp, 7, 4.6, 5.6, 1.2, font_size=13, color=WHITE)

# Bottom quote
quote_box = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(5.2), Inches(12.333), Inches(1.8))
quote_box.fill.solid()
quote_box.fill.fore_color.rgb = RGBColor(120, 140, 240)
quote_box.line.fill.background()

quote_text = slide5.shapes.add_textbox(Inches(0.7), Inches(5.5), Inches(11.933), Inches(1.2))
tf = quote_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "\"Random Forest is an ensemble learning method that constructs multiple decision trees\nand outputs the mode of their predictions for classification tasks.\""
p.font.size = Pt(16)
p.font.italic = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"
p.alignment = PP_ALIGN.CENTER

# ============ SLIDE 6: RESULTS ============
slide6 = prs.slides.add_slide(slide_layout)

background = slide6.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

# Title
add_title_box(slide6, "Model Performance & Results", 0.5, 0.4, 12.333, 1, font_size=40, color=PURPLE)

# Accuracy badge
acc_circle = slide6.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.8), Inches(1.6), Inches(2.5), Inches(2.5))
acc_circle.fill.solid()
acc_circle.fill.fore_color.rgb = TEAL
acc_circle.line.fill.background()

acc_text = slide6.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(2.5), Inches(1.2))
tf = acc_text.text_frame
p = tf.paragraphs[0]
p.text = "92%"
p.font.size = Pt(48)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

acc_label = slide6.shapes.add_textbox(Inches(0.8), Inches(3.2), Inches(2.5), Inches(0.5))
tf = acc_label.text_frame
p = tf.paragraphs[0]
p.text = "Accuracy"
p.font.size = Pt(18)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

# Classification Report Table
table_box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.8), Inches(1.6), Inches(4.5), Inches(2.8))
table_box.fill.solid()
table_box.fill.fore_color.rgb = LIGHT_GRAY
table_box.line.fill.background()

table_title = slide6.shapes.add_textbox(Inches(4), Inches(1.8), Inches(4.1), Inches(0.4))
tf = table_title.text_frame
p = tf.paragraphs[0]
p.text = "Classification Report"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = PURPLE
p.font.name = "Segoe UI"

# Table content
report_data = [
    ("Class", "Precision", "Recall", "F1-Score"),
    ("Approved", "94%", "97%", "95%"),
    ("Not Approved", "82%", "68%", "74%")
]

y_pos = 2.3
for row in report_data:
    x_pos = 4
    for j, cell in enumerate(row):
        cell_box = slide6.shapes.add_textbox(Inches(x_pos), Inches(y_pos), Inches(1.2), Inches(0.35))
        tf = cell_box.text_frame
        p = tf.paragraphs[0]
        p.text = cell
        p.font.size = Pt(12 if j == 0 else 11)
        p.font.bold = (y_pos == 2.3)
        p.font.color.rgb = DARK_GRAY if y_pos > 2.3 else PURPLE
        p.font.name = "Segoe UI"
        x_pos += 1.3
    y_pos += 0.45

# Confusion Matrix
cm_box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.6), Inches(1.6), Inches(4.2), Inches(2.8))
cm_box.fill.solid()
cm_box.fill.fore_color.rgb = RGBColor(253, 121, 168)
cm_box.line.fill.background()

cm_title = slide6.shapes.add_textbox(Inches(8.8), Inches(1.8), Inches(3.8), Inches(0.4))
tf = cm_title.text_frame
p = tf.paragraphs[0]
p.text = "Confusion Matrix"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"

cm_data = [
    ("", "Pred: Yes", "Pred: No"),
    ("Actual: Yes", "161 (TP)", "5 (FN)"),
    ("Actual: No", "11 (FP)", "23 (TN)")
]

y_pos = 2.3
for row in cm_data:
    x_pos = 8.9
    for j, cell in enumerate(row):
        cell_box = slide6.shapes.add_textbox(Inches(x_pos), Inches(y_pos), Inches(1.3), Inches(0.35))
        tf = cell_box.text_frame
        p = tf.paragraphs[0]
        p.text = cell
        p.font.size = Pt(11)
        p.font.bold = (y_pos == 2.3 or j == 0)
        p.font.color.rgb = WHITE
        p.font.name = "Segoe UI"
        x_pos += 1.3
    y_pos += 0.5

# Web Interface section
web_box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(4.7), Inches(12.333), Inches(2.5))
web_box.fill.solid()
web_box.fill.fore_color.rgb = PURPLE
web_box.line.fill.background()

web_title = slide6.shapes.add_textbox(Inches(0.7), Inches(4.9), Inches(11.933), Inches(0.5))
tf = web_title.text_frame
p = tf.paragraphs[0]
p.text = "Web Interface Features"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"

web_features = [
    "✓ User-friendly form with 11 input fields",
    "✓ Real-time prediction with confidence score",
    "✓ Beautiful, responsive design with animations",
    "✓ Attractive result modal with application summary"
]

y_pos = 5.5
for feature in web_features:
    feat_text = slide6.shapes.add_textbox(Inches(0.9), Inches(y_pos), Inches(11.933), Inches(0.4))
    tf = feat_text.text_frame
    p = tf.paragraphs[0]
    p.text = feature
    p.font.size = Pt(14)
    p.font.color.rgb = WHITE
    p.font.name = "Segoe UI"
    y_pos += 0.4

# ============ SLIDE 7: CONCLUSION ============
slide7 = prs.slides.add_slide(slide_layout)

# Purple gradient background
background = slide7.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = PURPLE

# Decorative shapes
shape1 = slide7.shapes.add_shape(MSO_SHAPE.OVAL, Inches(-1), Inches(5), Inches(4), Inches(4))
shape1.fill.solid()
shape1.fill.fore_color.rgb = RGBColor(120, 140, 240)
shape1.line.fill.background()

shape2 = slide7.shapes.add_shape(MSO_SHAPE.OVAL, Inches(11), Inches(-1), Inches(4), Inches(4))
shape2.fill.solid()
shape2.fill.fore_color.rgb = PINK
shape2.line.fill.background()

# Title
add_title_box(slide7, "Conclusion & Future Scope", 0.5, 0.5, 12.333, 1, font_size=44, color=WHITE)

# Conclusion box
conc_box = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.8), Inches(3))
conc_box.fill.solid()
conc_box.fill.fore_color.rgb = WHITE
conc_box.line.fill.background()

conc_title = slide7.shapes.add_textbox(Inches(1), Inches(2), Inches(5.4), Inches(0.5))
tf = conc_title.text_frame
p = tf.paragraphs[0]
p.text = "Conclusion"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = PURPLE
p.font.name = "Segoe UI"

conclusions = [
    "Successfully built 92% accurate loan prediction system",
    "Random Forest proved effective for classification",
    "Web interface makes it accessible for users",
    "Significantly reduces manual processing time"
]
add_bullet_points(slide7, conclusions, 1, 2.6, 5.4, 2, font_size=14)

# Future Scope box
future_box = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.8), Inches(3))
future_box.fill.solid()
future_box.fill.fore_color.rgb = TEAL
future_box.line.fill.background()

future_title = slide7.shapes.add_textbox(Inches(7), Inches(2), Inches(5.4), Inches(0.5))
tf = future_title.text_frame
p = tf.paragraphs[0]
p.text = "Future Scope"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = WHITE
p.font.name = "Segoe UI"

future_items = [
    "Integrate with real bank databases",
    "Add more features (credit score, employment history)",
    "Deploy as mobile application",
    "Implement deep learning models for comparison",
    "Add explainable AI features"
]
add_bullet_points(slide7, future_items, 7, 2.6, 5.4, 2, font_size=14, color=WHITE)

# Thank You message
thank_box = slide7.shapes.add_textbox(Inches(0.5), Inches(5.2), Inches(12.333), Inches(1))
tf = thank_box.text_frame
p = tf.paragraphs[0]
p.text = "Thank You!"
p.font.size = Pt(48)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

# Questions text
ques_box = slide7.shapes.add_textbox(Inches(0.5), Inches(6.2), Inches(12.333), Inches(0.5))
tf = ques_box.text_frame
p = tf.paragraphs[0]
p.text = "Questions & Discussion"
p.font.size = Pt(20)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

# Save presentation
output_path = r"c:\Users\Vignesh\Desktop\loan eligibility prediction 2\Loan_Eligibility_Presentation.pptx"
prs.save(output_path)
print(f"Presentation saved successfully to: {output_path}")
print("\nPresentation includes 7 slides:")
print("1. Title Slide")
print("2. Introduction & Problem Statement")
print("3. Dataset Overview")
print("4. System Architecture & Methodology")
print("5. Random Forest Classifier")
print("6. Model Performance & Results")
print("7. Conclusion & Future Scope")
