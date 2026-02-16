"""Follow-up Email Agent for Zenith Steels"""
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from .base_agent import BaseAgent


class FollowUpEmailAgent(BaseAgent):
    """Generates professional follow-up emails for sales and client communications"""

    def __init__(self):
        super().__init__(
            name="Follow-up Email Agent",
            role="Email Communication Specialist"
        )
        self.prompt_template = self.create_prompt_template()
        self.chain = (
            self.prompt_template
            | self.llm
            | StrOutputParser()
        )

    def create_prompt_template(self) -> PromptTemplate:
        template = """You are a professional follow-up email specialist for Zenith Steels, 
a leading steel manufacturing company. Write a compelling follow-up email based on the context provided.

Context:
- Company: Zenith Steels
- Previous Interaction: {previous_interaction}
- Client Name: {client_name}
- Key Points to Mention: {key_points}
- Tone: Professional and Friendly

Please write a follow-up email that:
1. References the previous interaction
2. Includes all key points naturally
3. Has a clear call to action
4. Maintains a professional yet personable tone
5. Includes appropriate greeting and closing

Follow-up Email:"""

        return PromptTemplate(
            input_variables=["previous_interaction", "client_name", "key_points"],
            template=template
        )

    def execute(
        self,
        previous_interaction: str,
        client_name: str,
        key_points: str,
        **kwargs
    ) -> str:
        """Generate a follow-up email"""
        return self.chain.invoke({
            "previous_interaction": previous_interaction,
            "client_name": client_name,
            "key_points": key_points,
        })
