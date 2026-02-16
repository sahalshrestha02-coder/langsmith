# Zenith Steels Multi-Agent Assistant - Configuration Guide

## Overview

This guide provides detailed setup and configuration instructions for the Zenith Steels Multi-Agent Assistant system.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser
- Internet connection
- Valid Google Gemini API key
- Valid LangSmith API key

## Installation Steps

### Step 1: Clone/Navigate to Project

```bash
cd /home/labuser/12_02_langsmith
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Required packages:**
- `flask==3.0.0` - Web framework
- `flask-cors==4.0.0` - CORS support
- `python-dotenv==1.0.0` - Environment variable management
- `langchain==0.1.0` - LLM framework
- `langchain-google-genai==0.0.1` - Google Gemini integration
- `google-generativeai==0.3.0` - Google AI SDK

### Step 3: Verify Environment Variables

The `.env` file already contains:
```
GEMINI_API_KEY=your_gemini_api_key_here
LANGCHAIN_API_KEY=your_langchain_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=your_project_name_here
```

**Note:** Keep these credentials secure. Do not commit `.env` to version control.

## Running the System

### Terminal 1: Start Backend Server

```bash
cd /home/labuser/12_02_langsmith/backend
python app.py
```

Expected output:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Terminal 2: Start Frontend

Option A - Direct file opening:
```bash
# Navigate to frontend folder and open index.html in browser
cd /home/labuser/12_02_langsmith/frontend
# Then open index.html with your default browser
```

Option B - Using Python HTTP server:
```bash
cd /home/labuser/12_02_langsmith/frontend
python -m http.server 8000
```

Then visit: `http://localhost:8000`

Option C - Using Python -m http.server on different port:
```bash
cd /home/labuser/12_02_langsmith/frontend
python -m http.server 3000
```

## Agent Configuration Details

### 1. Follow-up Email Agent

**Purpose:** Generate professional follow-up emails

**Required Fields:**
- `previous_interaction`: Description of the previous contact/meeting
- `client_name`: Name of the client or prospect
- `key_points`: Important points to include in the email

**Example Request:**
```json
{
  "previous_interaction": "Phone call about Q1 2026 steel requirements",
  "client_name": "John Smith, ABC Manufacturing Ltd",
  "key_points": "Discussed competitive pricing, fast shipping, quality certifications"
}
```

**Output:** Professional follow-up email ready to send

---

### 2. Weekly Sales Report Agent

**Purpose:** Generate comprehensive weekly sales reports

**Required Fields:**
- `week`: Week identifier (e.g., "Week of Feb 10, 2026")
- `total_revenue`: Total sales revenue for the week
- `units_sold`: Total units/tonnage sold
- `new_clients`: Number of new clients acquired
- `top_products`: Best-selling products with percentages
- `challenges`: Obstacles faced during the week

**Example Request:**
```json
{
  "week": "Week of Feb 10, 2026",
  "total_revenue": "$285,000",
  "units_sold": "1,250 tons",
  "new_clients": "3 new enterprise accounts",
  "top_products": "Stainless Steel (40%), Carbon Steel (35%), Specialty Alloys (25%)",
  "challenges": "Raw material shortage causing 10% delivery delays"
}
```

**Output:** Executive summary, performance metrics, recommendations

---

### 3. Product Specification Agent

**Purpose:** Answer technical product questions

**Required Fields:**
- `product_line`: Product category (e.g., "Stainless Steel")
- `query`: Specific question about the product

**Optional Fields:**
- `inventory_status`: Current inventory status (default: "Available")
- `related_products`: Related products to mention

**Example Request:**
```json
{
  "product_line": "Stainless Steel - Grade 304",
  "query": "What are the tensile strength specifications?",
  "inventory_status": "In stock - 500 tons available",
  "related_products": "Grade 316L for corrosive environments"
}
```

**Output:** Technical specifications, use cases, availability, alternatives

---

### 4. Client Meeting Preparation Agent

**Purpose:** Prepare comprehensive meeting briefs

**Required Fields:**
- `client_name`: Name of the client
- `meeting_date`: Date of the meeting
- `meeting_purpose`: Primary purpose of the meeting
- `client_history`: Background information about the client
- `key_objectives`: Main goals for the meeting

**Optional Fields:**
- `potential_challenges`: Known challenges or objections

**Example Request:**
```json
{
  "client_name": "XYZ Manufacturing Corporation",
  "meeting_date": "February 15, 2026",
  "meeting_purpose": "Discuss new product specifications and pricing",
  "client_history": "Long-term client since 2020, annual spend $500K",
  "key_objectives": "Present new product line, negotiate volume discount",
  "potential_challenges": "Budget constraints due to Q1 cash flow issues"
}
```

**Output:** Meeting brief, talking points, objection responses, follow-up plan

---

### 5. Proposal & Quotation Agent

**Purpose:** Generate professional proposals and quotations

**Required Fields:**
- `client_name`: Name of the client
- `project_description`: Description of the project or order
- `specifications`: Detailed specifications
- `quantity`: Order quantity
- `estimated_value`: Total estimated value

**Optional Fields:**
- `special_requirements`: Any special requirements
- `delivery_timeline`: Expected delivery timeline

**Example Request:**
```json
{
  "client_name": "Global Industries Ltd",
  "project_description": "Supply of high-grade stainless steel for automotive project",
  "specifications": "Grade 316L, 5mm thickness, custom dimensions",
  "quantity": "100 tons",
  "estimated_value": "$250,000",
  "special_requirements": "Must include third-party testing and certifications",
  "delivery_timeline": "4 weeks in 2 shipments"
}
```

**Output:** Professional proposal with pricing, timeline, terms

---

### 6. Monthly Review Deck Agent

**Purpose:** Generate executive presentation decks

**Required Fields:**
- `month`: Month being reviewed
- `total_revenue`: Total monthly revenue
- `revenue_growth`: Growth percentage
- `units_sold`: Total units sold
- `retention_rate`: Client retention rate
- `new_accounts`: Number of new accounts
- `market_share`: Market position
- `key_achievements`: Major milestones
- `challenges`: Challenges faced
- `goals_next_month`: Objectives for next month

**Example Request:**
```json
{
  "month": "January 2026",
  "total_revenue": "$1,250,000",
  "revenue_growth": "+15% YoY",
  "units_sold": "5,250 tons",
  "retention_rate": "92%",
  "new_accounts": "12 new clients",
  "market_share": "8.5% in regional market",
  "key_achievements": "Launched 3 new product lines, won 2 Fortune 500 clients",
  "challenges": "Supply chain delays, increased raw material costs",
  "goals_next_month": "10% revenue increase, launch customer portal, 5 new accounts"
}
```

**Output:** Comprehensive presentation deck outline with all sections

## API Reference

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### 1. Get All Agents
```
GET /api/agents
Response: List of all available agents with descriptions
```

#### 2. Health Check
```
GET /api/health
Response: System status and available agents
```

#### 3. Get Agent Template
```
GET /api/agents/{agent_id}/template
Response: Required and optional fields for the agent
```

Available agent IDs:
- `follow_up_email`
- `weekly_sales_report`
- `product_spec`
- `meeting_prep`
- `proposal_quotation`
- `monthly_review_deck`

#### 4. Execute Agent
```
POST /api/agents/{agent_id}/execute
Content-Type: application/json

Body: {field1: "value1", field2: "value2"}
Response: Generated content from the agent
```

### Example API Call (using curl)

```bash
curl -X POST http://localhost:5000/api/agents/follow_up_email/execute \
  -H "Content-Type: application/json" \
  -d '{
    "previous_interaction": "Initial consultation",
    "client_name": "John Doe",
    "key_points": "Discussed pricing and delivery"
  }'
```

## Troubleshooting

### Issue: "Connection refused" when accessing frontend
**Solution:** 
- Make sure backend is running on port 5000
- Check firewall settings
- Verify Flask app is not crashed

### Issue: "ImportError: No module named 'flask'"
**Solution:**
```bash
pip install -r requirements.txt
# Or individually:
pip install flask flask-cors python-dotenv langchain langchain-google-genai
```

### Issue: "ModuleNotFoundError: No module named 'google.generativeai'"
**Solution:**
```bash
pip install google-generativeai
```

### Issue: API returns "Unauthorized" or API key error
**Solution:**
- Verify `.env` file exists in the project root
- Check API keys are correct and active
- Ensure keys are on separate lines without quotes

### Issue: Frontend shows "Loading..." but never completes
**Solution:**
- Check browser console for errors (F12)
- Verify CORS is enabled in Flask (flask-cors installed)
- Check network tab to see if requests are reaching backend
- Restart the Flask server

### Issue: Port 5000 already in use
**Solution:**
```bash
# Option 1: Kill the process using port 5000
lsof -ti:5000 | xargs kill -9

# Option 2: Use different port
# Edit backend/app.py and change: app.run(debug=True, port=5001)
```

## Advanced Configuration

### Custom Port for Backend

Edit `backend/app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=8000)  # Change port here
```

Then update frontend API URL in `frontend/index.html`:
```javascript
const API_BASE_URL = 'http://localhost:8000/api';
```

### Disable Debug Mode (Production)

Edit `backend/app.py`:
```python
if __name__ == '__main__':
    app.run(debug=False, port=5000)
```

### Customize Temperature Settings

Edit `agents/base_agent.py`:
```python
self.llm = ChatGoogleGenerativeAI(
    model="gemini-pro",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.3,  # Lower = more focused, Higher = more creative
)
```

## Performance Tips

1. **Cache results** - Store frequently used results to reduce API calls
2. **Batch operations** - Process multiple requests together
3. **Monitor API usage** - Track LangSmith dashboard for usage patterns
4. **Optimize prompts** - Keep prompts concise for faster responses
5. **Rate limiting** - Implement request throttling for high volume

## Security Considerations

1. **Never commit .env** - Always add to .gitignore
2. **Rotate API keys** - Periodically update credentials
3. **Use HTTPS in production** - Add SSL certificates
4. **Implement authentication** - Add user login for production
5. **Validate inputs** - Sanitize all form inputs
6. **Rate limit API** - Prevent abuse and DoS attacks

## Support & Assistance

For issues or questions:
1. Check the troubleshooting section above
2. Review logs in the terminal
3. Check LangSmith dashboard for API errors
4. Verify all dependencies are installed
