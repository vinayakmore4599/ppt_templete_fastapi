# Environment Variables Configuration

## Perplexity AI Configuration

Create a `.env` file in the frontend directory with:

```env
REACT_APP_PERPLEXITY_API_KEY=your_perplexity_api_key_here
REACT_APP_API_MODEL=sonar
REACT_APP_API_URL=https://api.perplexity.ai/chat/completions
```

Or simply enter your API key in the web interface when you start the application.

## Security Note

**Never commit API keys to GitHub!** Always use environment variables or enter them through the UI.
