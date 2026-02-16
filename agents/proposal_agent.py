"""Proposal & Quotation Agent for Zenith Steels"""
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from .base_agent import BaseAgent


class ProposalQuotationAgent(BaseAgent):
    """Generates professional proposals and quotations"""

    def __init__(self):
        super().__init__(
            name="Proposal & Quotation Agent",
            role="Sales Proposal Specialist"
        )
        self.prompt_template = self.create_prompt_template()
        self.chain = (
            self.prompt_template
            | self.llm
            | StrOutputParser()
        )

    def create_prompt_template(self) -> PromptTemplate:
        template = """You are a professional proposal and quotation specialist for Zenith Steels.
Generate a compelling proposal or quotation based on the client requirements.

Request Details:
- Client Name: {client_name}
- Project/Order Description: {project_description}
- Specifications: {specifications}
- Quantity: {quantity}
- Estimated Value: {estimated_value}
- Special Requirements: {special_requirements}
- Delivery Timeline: {delivery_timeline}

Please create:
1. Professional Header (with Zenith Steels branding info)
2. Executive Summary (project overview)
3. Detailed Scope of Work (what will be delivered)
4. Product/Service Specifications (detailed breakdown)
5. Pricing Breakdown (itemized costs)
6. Timeline and Delivery (milestones and dates)
7. Terms & Conditions (payment terms, warranties)
8. Value Proposition (why Zenith Steels is the best choice)
9. Next Steps and Contact Information

Proposal/Quotation:"""

        return PromptTemplate(
            input_variables=[
                "client_name",
                "project_description",
                "specifications",
                "quantity",
                "estimated_value",
                "special_requirements",
                "delivery_timeline"
            ],
            template=template
        )

    def execute(
        self,
        client_name: str,
        project_description: str,
        specifications: str,
        quantity: str,
        estimated_value: str,
        special_requirements: str = "None",
        delivery_timeline: str = "To be determined",
        **kwargs
    ) -> str:
        """Generate a proposal or quotation"""
        return self.chain.invoke({
            "client_name": client_name,
            "project_description": project_description,
            "specifications": specifications,
            "quantity": quantity,
            "estimated_value": estimated_value,
            "special_requirements": special_requirements,
            "delivery_timeline": delivery_timeline,
        })
