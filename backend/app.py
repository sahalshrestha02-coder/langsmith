"""Flask API backend for Zenith Steels Multi-Agent System"""
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
load_dotenv()
import sys
import time

# Add agents directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from agents import (
    FollowUpEmailAgent,
    WeeklySalesReportAgent,
    ProductSpecAgent,
    ClientMeetingPrepAgent,
    ProposalQuotationAgent,
    MonthlyReviewDeckAgent,
)

# Environment loaded at the top

app = Flask(__name__)
CORS(app)

# Simple cache for agent responses (TTL: 1 hour)
response_cache = {}
CACHE_TTL = 3600

def get_cache_key(agent_id, data):
    """Generate cache key from agent_id and input data"""
    import hashlib
    import json
    key_str = f"{agent_id}:{json.dumps(data, sort_keys=True)}"
    return hashlib.md5(key_str.encode()).hexdigest()

def get_cached_response(cache_key):
    """Get response from cache if not expired"""
    if cache_key in response_cache:
        response_data, timestamp = response_cache[cache_key]
        if time.time() - timestamp < CACHE_TTL:
            return response_data
        else:
            del response_cache[cache_key]
    return None

def cache_response(cache_key, response_data):
    """Cache response with timestamp"""
    response_cache[cache_key] = (response_data, time.time())

# Initialize agents
agents = {
    "follow_up_email": FollowUpEmailAgent(),
    "weekly_sales_report": WeeklySalesReportAgent(),
    "product_spec": ProductSpecAgent(),
    "meeting_prep": ClientMeetingPrepAgent(),
    "proposal_quotation": ProposalQuotationAgent(),
    "monthly_review_deck": MonthlyReviewDeckAgent(),
}


@app.route('/api/agents', methods=['GET'])
def get_agents():
    """Get list of available agents and their information"""
    agent_list = []
    for key, agent in agents.items():
        agent_list.append({
            "id": key,
            **agent.get_agent_info()
        })
    return jsonify(agent_list)


@app.route('/api/agents/<agent_id>/execute', methods=['POST'])
def execute_agent(agent_id):
    """Execute a specific agent with the provided parameters"""
    if agent_id not in agents:
        return jsonify({"error": f"Agent '{agent_id}' not found"}), 404

    data = request.get_json()
    
    # Check cache first
    cache_key = get_cache_key(agent_id, data)
    cached_result = get_cached_response(cache_key)
    if cached_result:
        return jsonify({
            "agent_id": agent_id,
            "status": "success",
            "result": cached_result,
            "from_cache": True
        })
    
    try:
        start_time = time.time()
        agent = agents[agent_id]
        
        # Log the execution start
        print(f"[{agent_id}] Starting agent execution with data: {list(data.keys())}")
        
        # Execute the agent
        result = agent.execute(**data)
        
        elapsed = time.time() - start_time
        
        print(f"[{agent_id}] Agent execution completed in {elapsed:.2f}s")
        
        # Cache the response
        cache_response(cache_key, result)
        
        return jsonify({
            "agent_id": agent_id,
            "status": "success",
            "result": result,
            "execution_time": round(elapsed, 2),
            "from_cache": False
        })
    except Exception as e:
        elapsed = time.time() - start_time
        error_msg = str(e)
        print(f"[{agent_id}] Error after {elapsed:.2f}s: {error_msg}")
        
        return jsonify({
            "agent_id": agent_id,
            "status": "error",
            "error": error_msg,
            "execution_time": round(elapsed, 2)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "available_agents": len(agents),
        "agents": list(agents.keys())
    })


@app.route('/api/agents/follow_up_email/template', methods=['GET'])
def follow_up_email_template():
    """Get template for follow-up email agent"""
    return jsonify({
        "agent_id": "follow_up_email",
        "required_fields": [
            "previous_interaction",
            "client_name",
            "key_points"
        ],
        "description": "Generates professional follow-up emails"
    })


@app.route('/api/agents/weekly_sales_report/template', methods=['GET'])
def weekly_sales_report_template():
    """Get template for weekly sales report agent"""
    return jsonify({
        "agent_id": "weekly_sales_report",
        "required_fields": [
            "week",
            "total_revenue",
            "units_sold",
            "new_clients",
            "top_products",
            "challenges"
        ],
        "description": "Generates comprehensive weekly sales reports"
    })


@app.route('/api/agents/product_spec/template', methods=['GET'])
def product_spec_template():
    """Get template for product spec agent"""
    return jsonify({
        "agent_id": "product_spec",
        "required_fields": [
            "product_line",
            "query"
        ],
        "optional_fields": [
            "inventory_status",
            "related_products"
        ],
        "description": "Handles product specification queries"
    })


@app.route('/api/agents/meeting_prep/template', methods=['GET'])
def meeting_prep_template():
    """Get template for meeting prep agent"""
    return jsonify({
        "agent_id": "meeting_prep",
        "required_fields": [
            "client_name",
            "meeting_date",
            "meeting_purpose",
            "client_history",
            "key_objectives"
        ],
        "optional_fields": [
            "potential_challenges"
        ],
        "description": "Prepares comprehensive client meeting briefs"
    })


@app.route('/api/agents/proposal_quotation/template', methods=['GET'])
def proposal_quotation_template():
    """Get template for proposal/quotation agent"""
    return jsonify({
        "agent_id": "proposal_quotation",
        "required_fields": [
            "client_name",
            "project_description",
            "specifications",
            "quantity",
            "estimated_value"
        ],
        "optional_fields": [
            "special_requirements",
            "delivery_timeline"
        ],
        "description": "Generates professional proposals and quotations"
    })


@app.route('/api/agents/monthly_review_deck/template', methods=['GET'])
def monthly_review_deck_template():
    """Get template for monthly review deck agent"""
    return jsonify({
        "agent_id": "monthly_review_deck",
        "required_fields": [
            "month",
            "total_revenue",
            "revenue_growth",
            "units_sold",
            "retention_rate",
            "new_accounts",
            "market_share",
            "key_achievements",
            "challenges",
            "goals_next_month"
        ],
        "description": "Generates comprehensive monthly review presentation decks"
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
