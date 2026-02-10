"""
Script to create sample PowerPoint templates for testing
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN


def create_business_template():
    """Create a business presentation template"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "{{PRESENTATION_TITLE}}"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "{{SUBTITLE}}"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(24)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # Author
    author_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(0.5))
    author_frame = author_box.text_frame
    author_frame.text = "{{AUTHOR_NAME}}"
    author_para = author_frame.paragraphs[0]
    author_para.font.size = Pt(18)
    author_para.alignment = PP_ALIGN.CENTER
    
    # Date
    date_box = slide.shapes.add_textbox(Inches(1), Inches(6.2), Inches(8), Inches(0.5))
    date_frame = date_box.text_frame
    date_frame.text = "{{DATE}}"
    date_para = date_frame.paragraphs[0]
    date_para.font.size = Pt(16)
    date_para.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Agenda
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Agenda"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(4))
    content_frame = content_box.text_frame
    content_frame.text = "{{AGENDA_ITEMS}}"
    content_para = content_frame.paragraphs[0]
    content_para.font.size = Pt(20)
    
    # Slide 3: Content Slide
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "{{SLIDE_TITLE}}"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    
    content_box = slide.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(4.5))
    content_frame = content_box.text_frame
    content_frame.text = "{{MAIN_CONTENT}}"
    content_para = content_frame.paragraphs[0]
    content_para.font.size = Pt(18)
    
    # Slide 4: Thank You
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "{{THANK_YOU_MESSAGE}}"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.alignment = PP_ALIGN.CENTER
    
    contact_box = slide.shapes.add_textbox(Inches(1), Inches(5), Inches(8), Inches(1))
    contact_frame = contact_box.text_frame
    contact_frame.text = "{{CONTACT_INFO}}"
    contact_para = contact_frame.paragraphs[0]
    contact_para.font.size = Pt(18)
    contact_para.alignment = PP_ALIGN.CENTER
    
    prs.save('templates/Business_Presentation.pptx')
    print("✓ Created: Business_Presentation.pptx")


def create_marketing_template():
    """Create a marketing presentation template"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "{{CAMPAIGN_TITLE}}"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.alignment = PP_ALIGN.CENTER
    
    tagline_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(1))
    tagline_frame = tagline_box.text_frame
    tagline_frame.text = "{{TAGLINE}}"
    tagline_para = tagline_frame.paragraphs[0]
    tagline_para.font.size = Pt(28)
    tagline_para.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Overview
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Campaign Overview"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    
    objectives_box = slide.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(7), Inches(2))
    objectives_frame = objectives_box.text_frame
    objectives_frame.text = "{{OBJECTIVES}}"
    objectives_para = objectives_frame.paragraphs[0]
    objectives_para.font.size = Pt(18)
    
    target_box = slide.shapes.add_textbox(Inches(1.5), Inches(4.2), Inches(7), Inches(2))
    target_frame = target_box.text_frame
    target_frame.text = "{{TARGET_AUDIENCE}}"
    target_para = target_frame.paragraphs[0]
    target_para.font.size = Pt(18)
    
    # Slide 3: Strategy
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Strategy & Tactics"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    
    strategy_box = slide.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(4))
    strategy_frame = strategy_box.text_frame
    strategy_frame.text = "{{STRATEGY_DETAILS}}"
    strategy_para = strategy_frame.paragraphs[0]
    strategy_para.font.size = Pt(18)
    
    prs.save('templates/Marketing_Campaign.pptx')
    print("✓ Created: Marketing_Campaign.pptx")


def create_project_proposal_template():
    """Create a project proposal template"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(7), Inches(1.2))
    title_frame = title_box.text_frame
    title_frame.text = "{{PROJECT_NAME}}"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(1.5), Inches(4), Inches(7), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Project Proposal"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(24)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    presenter_box = slide.shapes.add_textbox(Inches(1.5), Inches(5.5), Inches(7), Inches(0.5))
    presenter_frame = presenter_box.text_frame
    presenter_frame.text = "{{PRESENTER_NAME}}"
    presenter_para = presenter_frame.paragraphs[0]
    presenter_para.font.size = Pt(18)
    presenter_para.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Problem Statement
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Problem Statement"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    
    problem_box = slide.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(4))
    problem_frame = problem_box.text_frame
    problem_frame.text = "{{PROBLEM_DESCRIPTION}}"
    problem_para = problem_frame.paragraphs[0]
    problem_para.font.size = Pt(20)
    
    # Slide 3: Proposed Solution
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Proposed Solution"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    
    solution_box = slide.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(4))
    solution_frame = solution_box.text_frame
    solution_frame.text = "{{SOLUTION_DETAILS}}"
    solution_para = solution_frame.paragraphs[0]
    solution_para.font.size = Pt(20)
    
    # Slide 4: Timeline & Budget
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Timeline & Budget"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    
    timeline_box = slide.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(1.8))
    timeline_frame = timeline_box.text_frame
    timeline_frame.text = "{{TIMELINE}}"
    timeline_para = timeline_frame.paragraphs[0]
    timeline_para.font.size = Pt(18)
    
    budget_box = slide.shapes.add_textbox(Inches(1.5), Inches(4.2), Inches(7), Inches(2))
    budget_frame = budget_box.text_frame
    budget_frame.text = "{{BUDGET_BREAKDOWN}}"
    budget_para = budget_frame.paragraphs[0]
    budget_para.font.size = Pt(18)
    
    prs.save('templates/Project_Proposal.pptx')
    print("✓ Created: Project_Proposal.pptx")


def create_simple_template():
    """Create a simple 3-slide template"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(2), Inches(3), Inches(6), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "{{TITLE}}"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Content
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    heading_box = slide.shapes.add_textbox(Inches(1), Inches(0.8), Inches(8), Inches(1))
    heading_frame = heading_box.text_frame
    heading_frame.text = "{{HEADING}}"
    heading_para = heading_frame.paragraphs[0]
    heading_para.font.size = Pt(40)
    heading_para.font.bold = True
    
    body_box = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(7), Inches(4))
    body_frame = body_box.text_frame
    body_frame.text = "{{CONTENT}}"
    body_para = body_frame.paragraphs[0]
    body_para.font.size = Pt(22)
    
    # Slide 3: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    conclusion_box = slide.shapes.add_textbox(Inches(2), Inches(3), Inches(6), Inches(2))
    conclusion_frame = conclusion_box.text_frame
    conclusion_frame.text = "{{CONCLUSION}}"
    conclusion_para = conclusion_frame.paragraphs[0]
    conclusion_para.font.size = Pt(32)
    conclusion_para.alignment = PP_ALIGN.CENTER
    
    prs.save('templates/Simple_Template.pptx')
    print("✓ Created: Simple_Template.pptx")


if __name__ == "__main__":
    print("Creating sample PowerPoint templates...\n")
    
    try:
        create_business_template()
        create_marketing_template()
        create_project_proposal_template()
        create_simple_template()
        
        print("\n✅ All templates created successfully!")
        print("\nTemplates created:")
        print("  1. Business_Presentation.pptx - 4 slides (Title, Agenda, Content, Thank You)")
        print("  2. Marketing_Campaign.pptx - 3 slides (Campaign Title, Overview, Strategy)")
        print("  3. Project_Proposal.pptx - 4 slides (Title, Problem, Solution, Timeline)")
        print("  4. Simple_Template.pptx - 3 slides (Title, Content, Conclusion)")
        print("\nYou can now use these templates with the FastAPI server!")
        
    except Exception as e:
        print(f"\n❌ Error creating templates: {str(e)}")
        print("\nMake sure you have installed the required packages:")
        print("  pip install python-pptx")
