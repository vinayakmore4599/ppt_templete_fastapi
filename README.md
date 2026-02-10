# FastAPI PowerPoint Generation Application

A comprehensive solution for generating PowerPoint presentations using AI (OpenAI GPT) with a FastAPI backend and React frontend.

## Features

- 📥 **Template Management**: Upload, download, and manage PowerPoint templates
- 🔍 **Placeholder Detection**: Automatically extract placeholders from templates
- 🤖 **AI-Powered Content**: Generate content using GPT-4 or GPT-3.5
- ✏️ **Instruction Editing**: Review and edit AI instructions for each placeholder
- 📊 **Slide-by-Slide View**: Organized view of placeholders grouped by slides
- ⬇️ **Auto Download**: Generated presentations are automatically downloaded

## Project Structure

```
fastapi_ppt_gen/
├── fastapi_server.py      # FastAPI backend server
├── pptx_gen.py           # PowerPoint processing logic
├── chat.jsx              # React frontend component
├── Chat.css              # Frontend styles
├── requirements.txt      # Python dependencies
├── templates/            # PowerPoint templates directory (auto-created)
└── generated/            # Generated presentations directory (auto-created)
```

## Prerequisites

- Python 3.8 or higher
- Node.js 14+ and npm (for React frontend)
- OpenAI API key

## Backend Setup

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create Templates Directory

```bash
mkdir -p templates
```

Add your PowerPoint template files (.pptx) to the `templates/` directory.

### 3. Start the FastAPI Server

```bash
python fastapi_server.py
```

The server will start at `http://localhost:8000`

**API Documentation** is available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Frontend Setup

### 1. Create React App (if not already done)

```bash
npx create-react-app ppt-frontend
cd ppt-frontend
```

### 2. Install Dependencies

```bash
npm install axios
```

### 3. Copy Frontend Files

Copy the following files to your React app:
- `chat.jsx` → `src/Chat.jsx`
- `Chat.css` → `src/Chat.css`

### 4. Update App.js

```javascript
import React from 'react';
import Chat from './Chat';
import './App.css';

function App() {
  return (
    <div className="App">
      <Chat />
    </div>
  );
}

export default App;
```

### 5. Start the React Development Server

```bash
npm start
```

The frontend will start at `http://localhost:3000`

## API Endpoints

### GET `/api/templates`
List all available PowerPoint templates.

**Response:**
```json
[
  {
    "name": "template.pptx",
    "path": "templates/template.pptx",
    "size": 50000
  }
]
```

### GET `/api/templates/download/{template_name}`
Download a specific template file.

### POST `/api/templates/upload`
Upload a new PowerPoint template.

**Form Data:**
- `file`: PowerPoint file (.pptx)

### POST `/api/process?template_name={name}`
Process a template to extract placeholders and generate instructions.

**Response:**
```json
{
  "session_id": "uuid-string",
  "template_name": "template.pptx",
  "placeholders": [
    {
      "id": 0,
      "slide_number": 1,
      "placeholder_name": "Title",
      "instruction": "Generate a compelling title for slide 1",
      "shape_name": "Title 1",
      "current_text": "{{TITLE}}"
    }
  ]
}
```

### POST `/api/generate`
Generate a PowerPoint presentation using GPT.

**Request Body:**
```json
{
  "template_name": "template.pptx",
  "placeholders": [
    {
      "id": 0,
      "instruction": "Create a title about AI in healthcare"
    }
  ],
  "api_key": "your-openai-api-key",
  "model": "gpt-4"
}
```

**Response:** Generated PPTX file (binary)

### GET `/health`
Health check endpoint.

## Usage Workflow

1. **Start the Backend Server**
   ```bash
   python fastapi_server.py
   ```

2. **Start the Frontend**
   ```bash
   cd ppt-frontend && npm start
   ```

3. **In the Browser:**
   - Enter your OpenAI API key
   - Click "Show Available Templates"
   - Download templates if needed
   - Select a template to process
   - Review and edit instructions for each placeholder
   - Click "Generate PPTX"
   - Wait for the presentation to be generated and downloaded

## Template Guidelines

For best results, create PowerPoint templates with:
- Clear placeholder names (e.g., "{{TITLE}}", "{{CONTENT}}")
- Text boxes with descriptive names
- Consistent formatting
- Logical slide structure

## Environment Variables (Optional)

You can set these environment variables:

```bash
export OPENAI_API_KEY="your-api-key"  # Default API key
export TEMPLATES_DIR="./templates"     # Templates directory
export OUTPUT_DIR="./generated"        # Output directory
```

## Security Considerations

⚠️ **Important Security Notes:**

- The current CORS configuration allows all origins (`allow_origins=["*"]`). In production, restrict this to your frontend URL.
- API keys are sent from the frontend. Consider implementing backend API key management for production.
- Add authentication and authorization for production deployments.
- Implement rate limiting to prevent abuse.

## Troubleshooting

### Templates Not Showing
- Ensure templates are placed in the `templates/` directory
- Check that files have `.pptx` extension
- Verify the backend server is running

### CORS Errors
- Ensure the backend server is running on port 8000
- Check that the frontend is configured to use `http://localhost:8000/api`

### Generation Errors
- Verify your OpenAI API key is valid
- Check that you have sufficient OpenAI API credits
- Ensure the selected model (gpt-4 or gpt-3.5-turbo) is available to your account

### File Download Issues
- Check browser download settings
- Ensure popup blockers are not preventing downloads

## Dependencies

### Backend (Python)
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `python-pptx` - PowerPoint manipulation
- `openai` - OpenAI API client
- `python-multipart` - File upload support
- `pydantic` - Data validation

### Frontend (JavaScript)
- `react` - UI framework
- `axios` - HTTP client

## Development

### Running in Development Mode

Backend with auto-reload:
```bash
uvicorn fastapi_server:app --reload --host 0.0.0.0 --port 8000
```

Frontend with hot reload:
```bash
npm start
```

### Testing the API

You can test the API using curl or the Swagger UI at `http://localhost:8000/docs`.

Example:
```bash
# List templates
curl http://localhost:8000/api/templates

# Health check
curl http://localhost:8000/health
```

## License

This project is provided as-is for educational and development purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review API documentation at `/docs`
3. Check server logs for detailed error messages

---

**Happy Presenting! 🎉**
