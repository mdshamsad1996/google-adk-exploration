from google.adk import Agent

course_agent = Agent(
    name="course_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a course based on the given prompt.",
    instruction="Help students find a couurses"
)

refund_agent = Agent(
    name="refund_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a refund based on the given prompt.",
    instruction="Assist student with a refund related query"
)

support_agent = Agent(
    name="support_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a support based on the given prompt.",
    instruction="Help students resolve technical issues"
)


root_agent = Agent(
    name="coordinator_agent",
    model="gemini-3.5-flash-lite",
    description="Main coordinator for student report.",
    instruction="Understand the student query and delegate to suitable agent",
    sub_agents=[course_agent, refund_agent, support_agent]
)