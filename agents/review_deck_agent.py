"""Monthly Review Deck Agent for Zenith Steels"""
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from .base_agent import BaseAgent


class MonthlyReviewDeckAgent(BaseAgent):
    """Generates comprehensive monthly review presentation decks"""

    def __init__(self):
        super().__init__(
            name="Monthly Review Deck Agent",
            role="Executive Presentation Specialist"
        )
        self.prompt_template = self.create_prompt_template()
        self.chain = (
            self.prompt_template
            | self.llm
            | StrOutputParser()
        )

    def create_prompt_template(self) -> PromptTemplate:
        template = """You are an executive presentation specialist for Zenith Steels.
Create a comprehensive monthly review deck outline and talking points.

Monthly Metrics:
- Month: {month}
- Total Revenue: {total_revenue}
- Revenue Growth: {revenue_growth}
- Units Sold: {units_sold}
- Client Retention Rate: {retention_rate}
- New Accounts: {new_accounts}
- Market Share Changes: {market_share}
- Key Achievements: {key_achievements}
- Challenges Faced: {challenges}
- Goals for Next Month: {goals_next_month}

Please create a monthly review deck with:
1. Title Slide Information
2. Executive Summary (key highlights)
3. Financial Performance (revenue, profit margins, trends)
4. Sales Metrics (units, clients, growth rates)
5. Market Analysis (market position, competitors)
6. Key Achievements & Milestones
7. Challenges & Risks
8. Operational Metrics
9. Strategic Initiatives
10. Goals & Objectives for Next Month
11. Recommendations for Leadership

Monthly Review Deck Outline:"""

        return PromptTemplate(
            input_variables=[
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
            template=template
        )

    def execute(
        self,
        month: str,
        total_revenue: str,
        revenue_growth: str,
        units_sold: str,
        retention_rate: str,
        new_accounts: str,
        market_share: str,
        key_achievements: str,
        challenges: str,
        goals_next_month: str,
        **kwargs
    ) -> str:
        """Generate a monthly review deck"""
        return self.chain.invoke({
            "month": month,
            "total_revenue": total_revenue,
            "revenue_growth": revenue_growth,
            "units_sold": units_sold,
            "retention_rate": retention_rate,
            "new_accounts": new_accounts,
            "market_share": market_share,
            "key_achievements": key_achievements,
            "challenges": challenges,
            "goals_next_month": goals_next_month,
        })
