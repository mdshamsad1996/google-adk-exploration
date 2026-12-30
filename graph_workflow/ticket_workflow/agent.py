from google.adk import Agent,Workflow, Event
from google.adk.workflow import START
from pydantic import BaseModel
from typing import Literal


class Ticket(BaseModel):
    category: Literal["billing", "technical", "general"]
    query: str


ticket_classifier = Agent(
    name="ticket_classifier",
    model="gemini-3.5-flash-lite",
    description="Classifies a support ticket into one of three categories: billing, technical, or general.",
    instruction="""
    classify the student query into one of the these categories:
    technical: Login issues, video playback, website errors
    billing: Payment issues, regind, invoice, purchase issues
    general: Course information, Curriculum, Prerequisites    
    """,
    output_schema=Ticket, 
)

def route_ticket(node_input: Ticket):
    return Event(route=node_input.category, output=node_input)


technical_agent = Agent(
    name="technical_agent",
    model="gemini-3.5-flash-lite",
    input_schema=Ticket,
    instruction="""
    You are a technical support specialist.

    Understand the student's technical issue and provide
    step-by-step troubleshooting instructions.
    """,
)

billing_agent = Agent(
    name="billing_agent",
    model="gemini-3.5-flash-lite",
    input_schema=Ticket,
    instruction="""
    You are a billing support specialist.

    Help the student with their payment or refund issue.
    Ask for relevant transaction details if required.
    Do not invent payment or refund status.
    """,
)

general_agent = Agent(
    name="general_agent",
    model="gemini-3.5-flash-lite",
    input_schema=Ticket,
    instruction="""
    You are a general support specialist.

    Help the student with course-related queries.
    Do not invent course details or policies.
    """,
)


root_agent = Workflow(
    name="feedback_analysis_workflow",
    edges = [
        (START, ticket_classifier, route_ticket),
        (route_ticket,{"technical": technical_agent, "billing": billing_agent, "general": general_agent})
    ]
)

