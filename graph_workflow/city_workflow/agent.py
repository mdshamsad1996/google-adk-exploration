from google.adk import Agent, Event, Workflow
from google.adk.workflow import START


city_generator_agent = Agent(
    name="city_generator_agent",
    model="gemini-3.5-flash-lite",
    description="Generates a city based on the given prompt.",
    instruction="Return the name of a random city. Return only the name"
)


def look_up_time_function(node_input:str)->str:
 return Event(output=node_input,state={"time_info": "10:10 AM","city": node_input})

city_fact_agent = Agent(
    name="city_fact_agent",
    model="gemini-3.5-flash-lite",
    description="Generates an interesting fact about a city.",
    instruction="Return an interesting fact about the provided city."
)

def build_report_function(node_input:str, city:str, time_info:str)->str:
    report = (
       f"City: {city}\n"
       f"Local Time: {time_info}\n"
       f"Interesting Fact: {node_input}\n"
    )
    return Event(message=report)



root_agent = Workflow(
    name="root_agent",
    edges = [
        (START, city_generator_agent, look_up_time_function, city_fact_agent, build_report_function)
    ]
)