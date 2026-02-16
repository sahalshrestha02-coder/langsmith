"""Weekly Sales Report Agent for Zenith Steels"""
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from .base_agent import BaseAgent


class WeeklySalesReportAgent(BaseAgent):
    """Generates comprehensive weekly sales reports with analytics and insights"""

    def __init__(self):
        super().__init__(
            name="Weekly Sales Report Agent",
            role="Sales Analytics Specialist"
        )
        self.prompt_template = self.create_prompt_template()
        self.chain = (
            self.prompt_template
            | self.llm
            | StrOutputParser()
        )

    def create_prompt_template(self) -> PromptTemplate:
        template = """You are a sales analytics expert for Zenith Steels. 
Generate a professional weekly sales report based on the provided data.

Sales Data:
- Week: {week}
- Total Revenue: {total_revenue}
- Units Sold: {units_sold}
- New Clients: {new_clients}
- Top Products: {top_products}
- Challenges: {challenges}

Please create a weekly sales report that includes:
1. Executive Summary (key metrics and highlights)
2. Sales Performance (revenue, units, growth trends)
3. Top Performing Products (with breakdown)
4. New Client Acquisitions
5. Challenges and Obstacles Faced
6. Recommendations for Next Week
7. Key Takeaways

Weekly Sales Report:"""

        return PromptTemplate(
            input_variables=[
                "week",
                "total_revenue",
                "units_sold",
                "new_clients",
                "top_products",
                "challenges"
            ],
            template=template
        )

    def execute(
        self,
        week: str,
        total_revenue: str,
        units_sold: str,
        new_clients: str,
        top_products: str,
        challenges: str,
        **kwargs
    ) -> str:
        """Generate a weekly sales report"""
        return self.chain.invoke({
            "week": week,
            "total_revenue": total_revenue,
            "units_sold": units_sold,
            "new_clients": new_clients,
            "top_products": top_products,
            "challenges": challenges,
        })
