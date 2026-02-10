# Quick Start Guide

## Your Application is Ready! 🎉

### Current Status:
✅ Backend API Server: Running on http://localhost:8000
✅ Frontend React App: Running on http://localhost:3000
✅ Sample Templates: 4 templates created in `templates/` folder

## How to Use the Application:

### Step 1: Open the Web Interface
Open your browser and go to: **http://localhost:3000**

### Step 2: Configure API Key
- Enter your OpenAI API key in the "API Key" field
- Select your preferred GPT model (GPT-4 or GPT-3.5 Turbo)

### Step 3: View Templates
- Click "📥 Show Available Templates" button
- You'll see all 4 sample templates:
  - Business_Presentation.pptx
  - Marketing_Campaign.pptx
  - Project_Proposal.pptx
  - Simple_Template.pptx

### Step 4: Download Template (Optional)
- Click the "⬇️ Download" button to download any template to your computer
- This allows you to preview the template structure

### Step 5: Select Template
- Click the "✅ Select" button on the template you want to use
- The system will process the template and extract all placeholders
- The Rule Engine will automatically generate instructions for each placeholder

### Step 6: Review & Edit Instructions
- You'll see all placeholders organized by slide number
- Each placeholder shows:
  - Placeholder name
  - Current text (if any)
  - AI-generated instruction
- **Edit any instructions** you want to customize
- Click directly in the text area to modify instructions

### Step 7: Generate PPTX
- Click the "🎨 Generate PPTX" button
- The system will:
  1. Send your instructions to GPT
  2. Generate content for each placeholder
  3. Create a new PowerPoint file
  4. **Automatically download** it to your computer

### Step 8: Done!
- Your generated PowerPoint will be in your Downloads folder
- You can start a new presentation by clicking "← Back to Templates"

## API Documentation
For advanced users, API docs are available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Stopping the Application
Press `Ctrl+C` in both terminal windows to stop the servers.

## Troubleshooting

### Frontend not loading?
```bash
cd frontend
npm start
```

### Backend not running?
```bash
python3 fastapi_server.py
```

### Need to recreate templates?
```bash
python3 create_sample_templates.py
```

---

**Enjoy creating presentations with AI! 🚀**
