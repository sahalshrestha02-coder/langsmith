"""Product Specification Query Agent for Zenith Steels"""
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from .base_agent import BaseAgent


class ProductSpecAgent(BaseAgent):
    """Handles product specification queries and technical information"""

    def __init__(self):
        super().__init__(
            name="Product Specification Agent",
            role="Technical Specifications Expert"
        )
        self.prompt_template = self.create_prompt_template()
        self.chain = (
            self.prompt_template
            | self.llm
            | StrOutputParser()
        )

    def create_prompt_template(self) -> PromptTemplate:
        template = """You are a technical specifications expert for Zenith Steels. 
Answer the product specification query professionally and comprehensively.

Product Information:
- Product Line: {product_line}
- Query: {query}
- Current Inventory: {inventory_status}
- Related Products: {related_products}

Please provide:
1. Direct Answer to the Query
2. Technical Specifications (if applicable)
3. Use Cases and Applications
4. Quality Standards and Certifications
5. Availability and Lead Times
6. Pricing Information (if relevant)
7. Alternative Products (if applicable)
8. Next Steps or Recommendations

Product Specification Response:"""

        return PromptTemplate(
            input_variables=[
                "product_line",
                "query",
                "inventory_status",
                "related_products"
            ],
            template=template
        )

    def execute(
        self,
        product_line: str,
        query: str,
        inventory_status: str = "Available",
        related_products: str = "None",
        **kwargs
    ) -> str:
        """Answer product specification queries"""
        return self.chain.invoke({
            "product_line": product_line,
            "query": query,
            "inventory_status": inventory_status,
            "related_products": related_products,
        })
