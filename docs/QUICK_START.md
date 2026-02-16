# QUICK START GUIDE

Welcome to the Zenith Steels Multi-Agent Assistant! This guide will get you up and running in 5 minutes.

## 📋 What You Get

✅ **Beautiful Modern Frontend** - Professional UI with 6 agent cards  
✅ **6 Specialized AI Agents** - Each handling a specific business task  
✅ **REST API Backend** - Easy integration potential  
✅ **Complete Documentation** - Setup, usage, API reference  
✅ **Real-World Examples** - Copy-paste ready scenarios  

## 🚀 Quick Start (5 Minutes)

### 1. Install Dependencies
```bash
cd /home/labuser/12_02_langsmith
pip install -r requirements.txt
```

### 2. Verify Setup
```bash
python verify.py
```

### 3. Start Backend Server (Terminal 1)
```bash
cd backend
python app.py
```
✅ You should see: `Running on http://127.0.0.1:5000`

### 4. Open Frontend (Terminal 2)
```bash
cd frontend
python -m http.server 8000
```
✅ Then open: `http://localhost:8000` in your browser

## 📱 Using the System

1. **Click an Agent Card** - Select the task you want to perform
2. **Fill in the Form** - Enter the required information
3. **Click Execute** - The AI generates your content
4. **Copy Result** - Use the copy button to save it
5. **Share & Use** - Use the output as-is or customize further

## 🤖 The 6 Agents

| Agent | Purpose | Best For |
|-------|---------|----------|
| 📧 Follow-up Email | Professional emails | Sales follow-ups |
| 📊 Sales Report | Weekly analytics | Management reporting |
| 🏭 Product Specs | Technical Q&A | Customer support |
| 👥 Meeting Prep | Strategic briefs | Client meetings |
| 📄 Proposals | Professional quotes | Sales proposals |
| 📈 Review Deck | Executive summaries | Monthly reports |

## 📁 Project Structure

```
12_02_langsmith/
├── .env                  ← API keys (already configured!)
├── backend/
│   └── app.py           ← Flask server
├── frontend/
│   └── index.html       ← Beautiful UI
├── agents/              ← AI agents
│   ├── base_agent.py
│   ├── follow_up_agent.py
│   ├── sales_report_agent.py
│   ├── product_spec_agent.py
│   ├── meeting_prep_agent.py
│   ├── proposal_agent.py
│   └── review_deck_agent.py
├── README.md            ← Full documentation
├── CONFIG.md            ← Detailed setup guide
└── EXAMPLES.md          ← Real-world examples
```

## 🔧 Troubleshooting

**"Connection refused"**
- Make sure backend is running on port 5000

**"Module not found"**
- Run: `pip install -r requirements.txt`

**"Port already in use"**
- Kill process: `lsof -ti:5000 | xargs kill -9`

**"API returns error"**
- Check .env file has valid Gemini and LangSmith keys

## 📚 Documentation

- **README.md** - Full feature overview
- **CONFIG.md** - Detailed configuration guide
- **EXAMPLES.md** - Real-world usage examples
- **verify.py** - System verification script

## 💡 Pro Tips

1. Use the examples in EXAMPLES.md as templates
2. Keep .env secure - never share API keys
3. Backend must run before frontend
4. Test with verify.py if anything seems wrong
5. Check browser console (F12) for frontend errors

## 🎯 Next Steps

1. ✅ Install dependencies
2. ✅ Run verification
3. ✅ Start backend server
4. ✅ Open frontend in browser
5. ✅ Try the "Follow-up Email" agent first
6. ✅ Explore other agents
7. ✅ Read EXAMPLES.md for advanced usage

## ❓ Need Help?

1. Check the troubleshooting section above
2. Review CONFIG.md for detailed setup
3. Look at EXAMPLES.md for usage patterns
4. Check logs in terminal for error messages

## 🎉 You're Ready!

Your Zenith Steels Multi-Agent Assistant is ready to use. Start with a simple task 
(like follow-up emails) to get familiar with the system, then try more complex tasks.

Happy automating! 🚀
