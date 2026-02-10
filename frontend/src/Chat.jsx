import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './Chat.css'; // Optional: Add your own styling

const API_BASE_URL = 'http://localhost:8000/api';

const Chat = () => {
  // State management
  const [templates, setTemplates] = useState([]);
  const [selectedTemplate, setSelectedTemplate] = useState(null);
  const [placeholders, setPlaceholders] = useState([]);
  const [sessionId, setSessionId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [apiKey, setApiKey] = useState('');
  const [showTemplates, setShowTemplates] = useState(false);
  const [currentStep, setCurrentStep] = useState('select'); // select, edit, generate
  const [gptModel, setGptModel] = useState('sonar');
  const [apiUrl, setApiUrl] = useState('https://api.perplexity.ai/chat/completions');

  // Fetch available templates
  const fetchTemplates = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await axios.get(`${API_BASE_URL}/templates`);
      setTemplates(response.data);
      setShowTemplates(true);
    } catch (err) {
      setError(`Error fetching templates: ${err.message}`);
      console.error('Error fetching templates:', err);
    } finally {
      setLoading(false);
    }
  };

  // Download a template
  const handleDownloadTemplate = async (templateName) => {
    try {
      const response = await axios.get(
        `${API_BASE_URL}/templates/download/${templateName}`,
        { responseType: 'blob' }
      );
      
      // Create download link
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', templateName);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (err) {
      setError(`Error downloading template: ${err.message}`);
      console.error('Error downloading template:', err);
    }
  };

  // Select a template and process it
  const handleSelectTemplate = async (templateName) => {
    try {
      setLoading(true);
      setError(null);
      setSelectedTemplate(templateName);
      
      // Process the template to get placeholders
      const response = await axios.post(
        `${API_BASE_URL}/process?template_name=${templateName}`
      );
      
      setSessionId(response.data.session_id);
      setPlaceholders(response.data.placeholders);
      setCurrentStep('edit');
      setShowTemplates(false);
    } catch (err) {
      setError(`Error processing template: ${err.message}`);
      console.error('Error processing template:', err);
    } finally {
      setLoading(false);
    }
  };

  // Update placeholder instruction
  const handleInstructionChange = (placeholderId, newInstruction) => {
    setPlaceholders(prevPlaceholders =>
      prevPlaceholders.map(ph =>
        ph.id === placeholderId
          ? { ...ph, instruction: newInstruction }
          : ph
      )
    );
  };

  // Generate PPTX
  const handleGeneratePPTX = async () => {
    if (!apiKey) {
      setError('Please enter your OpenAI API key');
      return;
    }

    try {
      setLoading(true);
      setError(null);
      setCurrentStep('generate');

      // Prepare request payload
      const payload = {
        template_name: selectedTemplate,
        placeholders: placeholders.map(ph => ({
          id: ph.id,
          instruction: ph.instruction
        })),
        api_key: apiKey,
        model: gptModel,
        api_url: apiUrl
      };

      // Make request to generate PPTX
      const response = await axios.post(
        `${API_BASE_URL}/generate`,
        payload,
        { responseType: 'blob' }
      );

      // Auto-download the generated file
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      const filename = `generated_presentation_${new Date().getTime()}.pptx`;
      link.setAttribute('download', filename);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);

      // Reset to initial state
      setCurrentStep('select');
      setSelectedTemplate(null);
      setPlaceholders([]);
      setSessionId(null);
      alert('Presentation generated and downloaded successfully!');
    } catch (err) {
      setError(`Error generating PPTX: ${err.message}`);
      console.error('Error generating PPTX:', err);
    } finally {
      setLoading(false);
    }
  };

  // Reset to initial state
  const handleReset = () => {
    setCurrentStep('select');
    setSelectedTemplate(null);
    setPlaceholders([]);
    setSessionId(null);
    setShowTemplates(false);
    setError(null);
  };

  // Group placeholders by slide
  const groupedPlaceholders = placeholders.reduce((acc, ph) => {
    if (!acc[ph.slide_number]) {
      acc[ph.slide_number] = [];
    }
    acc[ph.slide_number].push(ph);
    return acc;
  }, {});

  return (
    <div className="chat-container">
      <div className="chat-header">
        <h1>PowerPoint Generation Assistant</h1>
        <p>Create professional presentations with AI assistance</p>
      </div>

      {/* Error Display */}
      {error && (
        <div className="error-message">
          <span className="error-icon">⚠️</span>
          <span>{error}</span>
          <button onClick={() => setError(null)}>✕</button>
        </div>
      )}

      {/* Loading Indicator */}
      {loading && (
        <div className="loading-overlay">
          <div className="spinner"></div>
          <p>Processing...</p>
        </div>
      )}

      {/* Step 1: Template Selection */}
      {currentStep === 'select' && (
        <div className="step-container">
          <div className="api-key-section">
            <h3>Perplexity AI Configuration</h3>
            <div className="input-group">
              <label htmlFor="apiKey">API Key:</label>
              <input
                type="password"
                id="apiKey"
                value={apiKey}
                onChange={(e) => setApiKey(e.target.value)}
                placeholder="Enter your Perplexity API key"
                className="api-key-input"
              />
            </div>
            <div className="input-group">
              <label htmlFor="model">Model:</label>
              <select
                id="model"
                value={gptModel}
                onChange={(e) => setGptModel(e.target.value)}
                className="model-select"
              >
                <option value="sonar">Sonar</option>
                <option value="sonar-pro">Sonar Pro</option>
              </select>
            </div>
            <div className="input-group">
              <label htmlFor="apiUrl">API URL:</label>
              <input
                type="text"
                id="apiUrl"
                value={apiUrl}
                onChange={(e) => setApiUrl(e.target.value)}
                placeholder="API endpoint URL"
                className="api-key-input"
              />
            </div>
          </div>

          <div className="action-section">
            <button
              onClick={fetchTemplates}
              disabled={loading}
              className="btn btn-primary"
            >
              📥 Show Available Templates
            </button>
          </div>

          {/* Templates List */}
          {showTemplates && templates.length > 0 && (
            <div className="templates-section">
              <h3>Available Templates</h3>
              <div className="templates-grid">
                {templates.map((template, index) => (
                  <div key={index} className="template-card">
                    <div className="template-icon">📄</div>
                    <div className="template-info">
                      <h4>{template.name}</h4>
                      <p className="template-size">
                        {(template.size / 1024).toFixed(2)} KB
                      </p>
                    </div>
                    <div className="template-actions">
                      <button
                        onClick={() => handleDownloadTemplate(template.name)}
                        className="btn btn-secondary btn-sm"
                      >
                        ⬇️ Download
                      </button>
                      <button
                        onClick={() => handleSelectTemplate(template.name)}
                        className="btn btn-primary btn-sm"
                        disabled={!apiKey}
                      >
                        ✅ Select
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {showTemplates && templates.length === 0 && (
            <div className="no-templates">
              <p>No templates found. Please upload templates to the 'templates' folder.</p>
            </div>
          )}
        </div>
      )}

      {/* Step 2: Edit Instructions */}
      {currentStep === 'edit' && (
        <div className="step-container">
          <div className="step-header">
            <h2>Edit Instructions for: {selectedTemplate}</h2>
            <p>Review and modify the instructions for each placeholder</p>
          </div>

          <div className="placeholders-section">
            {Object.keys(groupedPlaceholders).sort((a, b) => a - b).map(slideNum => (
              <div key={slideNum} className="slide-group">
                <h3 className="slide-header">Slide {slideNum}</h3>
                <div className="placeholders-list">
                  {groupedPlaceholders[slideNum].map((placeholder) => (
                    <div key={placeholder.id} className="placeholder-item">
                      <div className="placeholder-header">
                        <span className="placeholder-name">
                          {placeholder.placeholder_name}
                        </span>
                        {placeholder.current_text && (
                          <span className="current-text">
                            Current: "{placeholder.current_text}"
                          </span>
                        )}
                      </div>
                      <div className="placeholder-instruction">
                        <label htmlFor={`instruction-${placeholder.id}`}>
                          Instruction:
                        </label>
                        <textarea
                          id={`instruction-${placeholder.id}`}
                          value={placeholder.instruction}
                          onChange={(e) =>
                            handleInstructionChange(placeholder.id, e.target.value)
                          }
                          rows={3}
                          className="instruction-textarea"
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>

          <div className="action-buttons">
            <button onClick={handleReset} className="btn btn-secondary">
              ← Back to Templates
            </button>
            <button
              onClick={handleGeneratePPTX}
              disabled={loading || !apiKey}
              className="btn btn-primary btn-large"
            >
              🎨 Generate PPTX
            </button>
          </div>
        </div>
      )}

      {/* Step 3: Generating */}
      {currentStep === 'generate' && (
        <div className="step-container">
          <div className="generating-message">
            <div className="spinner-large"></div>
            <h2>Generating Your Presentation...</h2>
            <p>This may take a few moments. Please wait.</p>
            <ul className="process-steps">
              <li>✓ Processing placeholders</li>
              <li>✓ Generating content with Perplexity AI ({gptModel})</li>
              <li>⏳ Creating PowerPoint file</li>
              <li>⏳ Preparing download</li>
            </ul>
          </div>
        </div>
      )}
    </div>
  );
};

export default Chat;
