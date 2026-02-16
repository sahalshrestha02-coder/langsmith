"""Client Meeting Preparation Agent for Zenith Steels"""
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from .base_agent import BaseAgent


class ClientMeetingPrepAgent(BaseAgent):
    """Prepares comprehensive client meeting briefs and talking points"""

    def __init__(self):
        super().__init__(
            name="Client Meeting Prep Agent",
            role="Meeting Strategy Specialist"
        )
        self.prompt_template = self.create_prompt_template()
        self.chain = (
            self.prompt_template
            | self.llm
            | StrOutputParser()
        )

    def create_prompt_template(self) -> PromptTemplate:
        template = """You are a client meeting preparation specialist for Zenith Steels.
Prepare a comprehensive briefing for the upcoming client meeting.

Meeting Details:
- Client Name: {client_name}
- Meeting Date: {meeting_date}
- Meeting Purpose: {meeting_purpose}
- Client History: {client_history}
- Key Objectives: {key_objectives}
- Potential Challenges: {potential_challenges}

Please prepare:
1. Executive Overview (client profile and history)
2. Meeting Objectives (clear, achievable goals)
3. Talking Points (key messages and value propositions)
4. Product/Service Recommendations (tailored to client needs)
5. Competitive Advantages (why choose Zenith Steels)
6. Potential Objections & Responses
7. Closing Strategy
8. Follow-up Plan
9. Required Materials/Documents

Meeting Preparation Brief:"""

        return PromptTemplate(
            input_variables=[
                "client_name",
                "meeting_date",
                "meeting_purpose",
                "client_history",
                "key_objectives",
                "potential_challenges"
            ],
            template=template
        )

    def execute(
        self,
        client_name: str,
        meeting_date: str,
        meeting_purpose: str,
        client_history: str,
        key_objectives: str,
        potential_challenges: str = "None identified",
        **kwargs
    ) -> str:
        """Generate client meeting preparation brief"""
        return self.chain.invoke({
            "client_name": client_name,
            "meeting_date": meeting_date,
            "meeting_purpose": meeting_purpose,
            "client_history": client_history,
            "key_objectives": key_objectives,
            "potential_challenges": potential_challenges,
        })
