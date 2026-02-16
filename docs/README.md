# Zenith Steels Multi-Agent Assistant

A sophisticated AI-powered business assistant system designed for Zenith Steels. This application features a beautiful modern frontend with six specialized AI agents that handle critical business tasks using Google's Gemini AI and LangChain.

## Features

### 🤖 Six Specialized AI Agents

1. **Follow-up Email Agent** 📧
   - Generates professional follow-up emails
   - Contextual and personalized communication
   - Perfect for sales and client relations

2. **Weekly Sales Report Agent** 📊
   - Creates comprehensive sales analytics
   - Tracks revenue, units sold, and client metrics
   - Provides actionable insights and recommendations

3. **Product Specification Agent** 🏭
   - Answers technical product questions
   - Provides detailed specifications
   - Handles inventory and availability inquiries

4. **Client Meeting Prep Agent** 👥
   - Prepares comprehensive meeting briefs
   - Generates talking points and strategies
   - Handles objection responses and follow-up plans

5. **Proposal & Quotation Agent** 📄
   - Creates professional proposals and quotations
   - Itemized pricing and timelines
   - Includes terms, conditions, and value propositions

6. **Monthly Review Deck Agent** 📈
   - Generates executive presentation decks
   - Comprehensive financial and operational metrics
   - Strategic recommendations and goal setting

### 🎨 Beautiful Modern Frontend

- Responsive design with Tailwind CSS
- Dark theme optimized for readability
- Interactive agent cards with smooth animations
- Real-time result display with copy functionality
- Professional gradient designs and icons

### 🔌 REST API Backend

- Flask-based REST API
- CORS enabled for frontend communication
- Dedicated endpoints for each agent
- Template/schema endpoints for form generation
- Health check monitoring

## Project Structure

```
12_02_langsmith/
├── .env                    # API keys (Gemini, LangSmith)
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── agents/
│   ├── __init__.py
│   ├── base_agent.py      # Base class for all agents
│   ├── follow_up_agent.py
│   ├── sales_report_agent.py
│   ├── product_spec_agent.py
│   ├── meeting_prep_agent.py
│   ├── proposal_agent.py
│   └── review_deck_agent.py
├── backend/
│   └── app.py            # Flask API server
└── frontend/
    └── index.html        # Beautiful React-like frontend
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

The `.env` file already contains:
- `GEMINI_API_KEY` - Google Gemini API key
- `LANGCHAIN_API_KEY` - LangSmith API key
- `LANGCHAIN_TRACING_V2` - Tracing enabled
- `LANGCHAIN_PROJECT` - Project name (zenith-steel-frontend)

### 3. Run the Backend

```bash
cd backend
python app.py
```

The API will start on `http://localhost:5000`

### 4. Open the Frontend

Option A: Open directly in a browser
```bash
cd frontend
# Open index.html in your default browser
```

Option B: Using Python's built-in server
```bash
cd frontend
python -m http.server 8000
# Visit http://localhost:8000
```

Option C: Using Node.js http-server (if installed)
```bash
cd frontend
http-server
```

## Usage

1. **Select an Agent**: Click on one of the agent cards on the home page
2. **Fill in the Form**: Enter the required parameters for the agent
3. **Execute**: Click the "Execute Agent" button
4. **View Results**: The AI-generated result will appear below
5. **Copy Results**: Use the copy button to save the output

## API Endpoints

### Get Available Agents
```
GET /api/agents
```

### Get Agent Template
```
GET /api/agents/{agent_id}/template
```

Available agent IDs:
- `follow_up_email`
- `weekly_sales_report`
- `product_spec`
- `meeting_prep`
- `proposal_quotation`
- `monthly_review_deck`

### Execute Agent
```
POST /api/agents/{agent_id}/execute
Content-Type: application/json

{
  "param1": "value1",
  "param2": "value2"
}
```

### Health Check
```
GET /api/health
```

## Example Usage

### Follow-up Email
```json
{
  "previous_interaction": "Discussed Q1 steel requirements",
  "client_name": "John Smith at ABC Manufacturing",
  "key_points": "Competitive pricing, fast delivery, quality assurance"
}
```

### Weekly Sales Report
```json
{
  "week": "Week of Feb 10, 2026",
  "total_revenue": "$285,000",
  "units_sold": "1,250 tons",
  "new_clients": "3 new accounts",
  "top_products": "Stainless Steel (40%), Carbon Steel (35%), Specialty Alloys (25%)",
  "challenges": "Supply chain delays from raw material shortage"
}
```

## Technology Stack

- **Frontend**: HTML5, CSS3 (Tailwind), JavaScript (Vanilla)
- **Backend**: Flask, Python 3.8+
- **AI/ML**: LangChain, Google Gemini
- **Monitoring**: LangSmith
- **Styling**: Tailwind CSS, Font Awesome Icons

## Environment Requirements

- Python 3.8+
- Modern web browser (Chrome, Firefox, Safari, Edge)
- Internet connection (for API access)

## Troubleshooting

### Backend won't start
- Check that port 5000 is not in use
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check that `.env` file exists with valid API keys

### Frontend can't connect to backend
- Ensure backend is running on `http://localhost:5000`
- Check browser console for CORS errors
- Verify Flask-CORS is installed: `pip install flask-cors`

### API returns 404
- Verify the agent ID matches the available agents
- Check the endpoint URL format

### Rate limiting or API errors
- Check your Gemini API quota
- Verify LangSmith API key is valid
- Check LangChain tracing configuration

## Future Enhancements

- Database integration for storing results
- User authentication and role-based access
- Agent chain composition for complex workflows
- Document upload support for context-aware generation
- Export to PDF/Word functionality
- Scheduling and automation features
- Multi-language support
- Advanced analytics and reporting

## License

Copyright © 2026 Zenith Steels. All rights reserved.

## Support

For issues or questions, please contact the development team.
