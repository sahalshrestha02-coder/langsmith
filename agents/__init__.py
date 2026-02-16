"""Zenith Steels Multi-Agent System"""
from .base_agent import BaseAgent
from .follow_up_agent import FollowUpEmailAgent
from .sales_report_agent import WeeklySalesReportAgent
from .product_spec_agent import ProductSpecAgent
from .meeting_prep_agent import ClientMeetingPrepAgent
from .proposal_agent import ProposalQuotationAgent
from .review_deck_agent import MonthlyReviewDeckAgent

__all__ = [
    "BaseAgent",
    "FollowUpEmailAgent",
    "WeeklySalesReportAgent",
    "ProductSpecAgent",
    "ClientMeetingPrepAgent",
    "ProposalQuotationAgent",
    "MonthlyReviewDeckAgent",
]

# Agent registry for easy access
AGENTS = {
    "follow_up_email": FollowUpEmailAgent,
    "weekly_sales_report": WeeklySalesReportAgent,
    "product_spec": ProductSpecAgent,
    "meeting_prep": ClientMeetingPrepAgent,
    "proposal_quotation": ProposalQuotationAgent,
    "monthly_review_deck": MonthlyReviewDeckAgent,
}
