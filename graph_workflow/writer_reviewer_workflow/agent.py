from google.adk import Agent, Workflow, Event
from google.adk.workflow import START
from pydantic import BaseModel, Field


MAX_REVISIONS = 3

class Review(BaseModel):
    artile: str
    score: int = Field(ge=0,le=10)
    feedback: str

writer_agent = Agent(
    name="writer_agent",
    model="gemini-3.5-flash-lite",
    description="Writes an article based on the given prompt.",
    instruction="""
    You are a professional article writer.
    If you receive a topic, write a short article on it.
    If you receive an existing article along with feedback,
    revise the article by incorporating the feedback.

    Return only the article.
    """,
)

reviewer_agent = Agent(
    name="reviewer_agent",
    model="gemini-3.5-flash-lite",
    description="Reviews an article and provides feedback.",
    instruction="""
    You are a strict article reviewer.

    Evaluate the provided article based on:
    - Clarity
    - Accuracy
    - Structure
    - Depth
    - Readability

    Assign an overall score between 0 and 10.
    Provide actionable feedback for improvement.
    Include the original article unchanged in your output.
    """,
    output_schema=Review
)

def route_review(node_input: Review, revision_count: int=0):
    if node_input.score >= 8 or revision_count >= MAX_REVISIONS:
        return Event(route="finish", output=node_input)

    return Event(route="revise", output=node_input, state={"revision_count": revision_count + 1})


def display_article(node_input: Review, revision_count: int=0):

    status = ("Article approved" if node_input.score >= 8 else "Maximum revisions reached") 
    
    return Event(message=(
        f"{node_input.artile}\n"
        f"Status: {status}\n"
        f"Quality Score: {node_input.score}\n"
        f"Total revisions: {revision_count}\n"
    ), state={"revision_count":0}
    )


root_agent = Workflow(
    name="article_refinement_workflow",
    edges = [
        (START, writer_agent, reviewer_agent, route_review),
        (route_review, {"revise": writer_agent, "finish": display_article})
    ],
)



