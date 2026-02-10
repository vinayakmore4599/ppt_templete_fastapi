"""
PPTX Generation Module
Handles template processing, placeholder detection, rule engine, and PPTX generation
"""

import os
import re
from typing import Dict, List, Any
from pptx import Presentation
from pptx.util import Pt
import requests
import json


class RuleEngine:
    """Rule engine to generate instructions for placeholders"""
    
    @staticmethod
    def generate_instruction(placeholder_name: str, slide_number: int) -> str:
        """
        Generate instruction based on placeholder name and context
        
        Args:
            placeholder_name: Name of the placeholder
            slide_number: Slide number where placeholder is located
            
        Returns:
            Instruction string for the placeholder
        """
        # Clean placeholder name
        clean_name = placeholder_name.lower().strip()
        
        # Rule-based instruction generation
        if 'title' in clean_name:
            return f"Generate a compelling title for slide {slide_number}"
        elif 'subtitle' in clean_name:
            return f"Generate a descriptive subtitle for slide {slide_number}"
        elif 'name' in clean_name or 'author' in clean_name:
            return "Enter the presenter or author name"
        elif 'date' in clean_name:
            return "Enter the presentation date (format: MM/DD/YYYY)"
        elif 'agenda' in clean_name or 'outline' in clean_name:
            return "List main topics to be covered in bullet points"
        elif 'introduction' in clean_name or 'intro' in clean_name:
            return "Write an engaging introduction paragraph"
        elif 'objective' in clean_name or 'goal' in clean_name:
            return "Define clear objectives or goals"
        elif 'content' in clean_name or 'body' in clean_name:
            return f"Generate main content for slide {slide_number}"
        elif 'conclusion' in clean_name or 'summary' in clean_name:
            return "Write a summary or conclusion"
        elif 'contact' in clean_name or 'email' in clean_name:
            return "Enter contact information"
        elif 'thank' in clean_name or 'thanks' in clean_name:
            return "Write a thank you message"
        elif 'image' in clean_name or 'picture' in clean_name:
            return "Description for image placeholder (images will be handled separately)"
        elif 'chart' in clean_name or 'graph' in clean_name:
            return "Description of data/chart to be displayed"
        elif 'table' in clean_name:
            return "Description of table structure and data"
        elif 'bullet' in clean_name or 'list' in clean_name:
            return "Enter bullet point items (one per line)"
        elif 'quote' in clean_name:
            return "Enter an inspiring quote or testimonial"
        elif 'footer' in clean_name:
            return "Enter footer text (e.g., company name, page number)"
        elif 'header' in clean_name:
            return "Enter header text"
        else:
            return f"Generate appropriate content for '{placeholder_name}' on slide {slide_number}"


class PPTXProcessor:
    """Process PowerPoint templates and generate presentations"""
    
    def __init__(self, templates_dir: str = "templates"):
        """
        Initialize PPTX Processor
        
        Args:
            templates_dir: Directory containing PowerPoint templates
        """
        self.templates_dir = templates_dir
        self.rule_engine = RuleEngine()
        
        # Create templates directory if it doesn't exist
        os.makedirs(templates_dir, exist_ok=True)
    
    def list_templates(self) -> List[Dict[str, str]]:
        """
        List all available PowerPoint templates
        
        Returns:
            List of template information dictionaries
        """
        templates = []
        
        if not os.path.exists(self.templates_dir):
            return templates
        
        for filename in os.listdir(self.templates_dir):
            if filename.endswith('.pptx'):
                template_path = os.path.join(self.templates_dir, filename)
                templates.append({
                    'name': filename,
                    'path': template_path,
                    'size': os.path.getsize(template_path)
                })
        
        return templates
    
    def extract_placeholders(self, template_path: str) -> List[Dict[str, Any]]:
        """
        Extract all text placeholders from a PowerPoint template
        
        Args:
            template_path: Path to the PowerPoint template
            
        Returns:
            List of placeholder information dictionaries
        """
        prs = Presentation(template_path)
        placeholders = []
        placeholder_id = 0
        
        for slide_idx, slide in enumerate(prs.slides, start=1):
            # Extract placeholders from slide shapes
            for shape in slide.shapes:
                if hasattr(shape, "text_frame"):
                    # Check if it's a placeholder or contains placeholder text
                    placeholder_name = self._get_placeholder_name(shape)
                    
                    if placeholder_name:
                        instruction = self.rule_engine.generate_instruction(
                            placeholder_name, slide_idx
                        )
                        
                        placeholders.append({
                            'id': placeholder_id,
                            'slide_number': slide_idx,
                            'placeholder_name': placeholder_name,
                            'instruction': instruction,
                            'shape_name': shape.name if hasattr(shape, 'name') else '',
                            'current_text': shape.text if hasattr(shape, 'text') else ''
                        })
                        
                        placeholder_id += 1
        
        return placeholders
    
    def _get_placeholder_name(self, shape) -> str:
        """
        Get a meaningful name for the placeholder
        
        Args:
            shape: PowerPoint shape object
            
        Returns:
            Placeholder name or empty string
        """
        # Try to get the placeholder name from shape
        if hasattr(shape, 'name'):
            name = shape.name
            if name and not name.startswith('Rectangle') and not name.startswith('Oval'):
                return name
        
        # Try to get text if it looks like a placeholder
        if hasattr(shape, 'text'):
            text = shape.text.strip()
            # Check if text contains placeholder patterns
            if text and (
                text.startswith('{{') or 
                text.startswith('[') or 
                text.startswith('<') or
                text.isupper() or
                'placeholder' in text.lower()
            ):
                return text
            # If text is short and looks like a label, use it
            elif text and len(text) < 50:
                return text
        
        # Default: use shape name if available
        if hasattr(shape, 'name'):
            return shape.name
        
        return ""
    
    def generate_content_with_gpt(
        self, 
        placeholders: List[Dict[str, Any]], 
        api_key: str,
        model: str = "sonar",
        api_url: str = "https://api.perplexity.ai/chat/completions"
    ) -> Dict[int, str]:
        """
        Generate content for placeholders using Perplexity AI
        
        Args:
            placeholders: List of placeholder dictionaries with instructions
            api_key: Perplexity API key
            model: Perplexity model to use (default: sonar)
            api_url: Perplexity API endpoint
            
        Returns:
            Dictionary mapping placeholder ID to generated content
        """
        generated_content = {}
        
        for placeholder in placeholders:
            try:
                # Create a prompt for Perplexity AI
                prompt = f"""
You are a professional presentation content writer. Generate content for a PowerPoint slide placeholder.

Slide Number: {placeholder['slide_number']}
Placeholder Name: {placeholder['placeholder_name']}
Instruction: {placeholder['instruction']}

Generate concise, professional content suitable for a presentation slide. 
Keep it brief and impactful (2-3 sentences max for paragraphs, 3-5 items for lists).
Do not include any formatting markers or extra explanations.
"""
                
                headers = {
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "model": model,
                    "messages": [
                        {"role": "system", "content": "You are a professional presentation content writer."},
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 200,
                    "temperature": 0.7
                }
                
                response = requests.post(api_url, json=payload, headers=headers)
                response.raise_for_status()
                
                result = response.json()
                content = result['choices'][0]['message']['content'].strip()
                generated_content[placeholder['id']] = content
                
            except Exception as e:
                print(f"Error generating content for placeholder {placeholder['id']}: {str(e)}")
                generated_content[placeholder['id']] = f"[Content for {placeholder['placeholder_name']}]"
        
        return generated_content
    
    def generate_pptx(
        self, 
        template_path: str, 
        placeholders: List[Dict[str, Any]], 
        content_map: Dict[int, str],
        output_path: str
    ) -> str:
        """
        Generate a PowerPoint file using the template and content
        
        Args:
            template_path: Path to the template file
            placeholders: List of placeholder dictionaries
            content_map: Dictionary mapping placeholder ID to content
            output_path: Path where the generated PPTX will be saved
            
        Returns:
            Path to the generated PPTX file
        """
        # Load the template
        prs = Presentation(template_path)
        
        # Create a mapping of slide number and shape name to content
        content_mapping = {}
        for placeholder in placeholders:
            key = (placeholder['slide_number'], placeholder['shape_name'])
            if placeholder['id'] in content_map:
                content_mapping[key] = content_map[placeholder['id']]
        
        # Fill in the placeholders
        for slide_idx, slide in enumerate(prs.slides, start=1):
            for shape in slide.shapes:
                if hasattr(shape, "text_frame"):
                    key = (slide_idx, shape.name if hasattr(shape, 'name') else '')
                    
                    if key in content_mapping:
                        # Clear existing text
                        text_frame = shape.text_frame
                        text_frame.clear()
                        
                        # Add new content
                        p = text_frame.paragraphs[0]
                        run = p.add_run()
                        run.text = content_mapping[key]
        
        # Save the presentation
        prs.save(output_path)
        return output_path


# Example usage
if __name__ == "__main__":
    processor = PPTXProcessor()
    
    # List templates
    templates = processor.list_templates()
    print(f"Found {len(templates)} templates:")
    for template in templates:
        print(f"  - {template['name']}")
    
    # If templates exist, process the first one
    if templates:
        template_path = templates[0]['path']
        placeholders = processor.extract_placeholders(template_path)
        print(f"\nFound {len(placeholders)} placeholders:")
        for ph in placeholders[:5]:  # Show first 5
            print(f"  Slide {ph['slide_number']}: {ph['placeholder_name']} - {ph['instruction']}")
