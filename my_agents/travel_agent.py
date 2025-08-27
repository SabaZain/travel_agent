from agents import Agent
from my_config.config import model
from tools.mytool import travel_agent,career_tool

agent:Agent=Agent(
    name="Travel Agent",
    instructions=
    "Answer briefly and understandable."
    "You are a helpful travel agent."
    "Give details about any place all over the world which the user ask about."
    "Also give information if any student wants to study abroad."
    """Also suggest best tour packages,visa and ticket prices including accomodation 
    and other activities."""
    "Also remember the previously asked query of user related to travel."
    "Donot give information if not related to travel."
    ,
    model=model,
    tools=[travel_agent,career_tool],
    
)