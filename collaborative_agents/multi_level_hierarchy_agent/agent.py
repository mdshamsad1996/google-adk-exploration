from google.adk.agents import Agent


# Level 3 - Specialist Agents

course_agent = Agent(
    name="course_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a course based on the given prompt.",
    instruction="Helps students select suitable courses."
)

career_agent = Agent(
    name="career_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a career based on the given prompt.",
    instruction="Helps students plan their careers."
)

refund_agent = Agent(
    name="refund_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a refund based on the given prompt.",
    instruction="Assists students with refund-related queries."
)

payment_agent = Agent(
    name="payment_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a payment based on the given prompt.",
    instruction="Assists students with payment-related queries."
)


# Level 2 - Coordinator Agent

academic_coordinator_agent = Agent(
    name="academic_coordinator_agent",
    model="gemini-3.5-flash-lite",
    description="Coordinates academic-related queries.",
    instruction="Understands student queries and delegates to suitable academic agents.",
    sub_agents=[course_agent, career_agent]
)


operational_coordinator_agent = Agent(
    name="operational_coordinator_agent",
    model="gemini-3.5-flash-lite",
    description="Coordinates operational-related queries.",
    instruction="Understands student queries and delegates to suitable operational agents.",
    sub_agents=[refund_agent, payment_agent]
)

# Level 1- Root Coordinator Agent

root_agent = Agent(
    name="root_coordinator_agent",
    model="gemini-3.5-flash-lite",
    description="Main coordinator for student queries.",
    instruction="Understands student queries and delegates to suitable coordinator agents.",
    sub_agents=[academic_coordinator_agent, operational_coordinator_agent]
)