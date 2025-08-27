from agents import function_tool

@function_tool
def travel_agent(destination:str)->str:
    """
    You are a helpful travel agent who helps people plan trips.
    """
    return f"""I am your travel planning assistant!
    You are interested to visit {destination}, please feel free to ask any query 
    related to best places, times to visit and travel tips."""
@function_tool
def career_tool()->str:
    """
    You are a helpful career counselling agent who helps students who wants 
    to study abroad and give complete information about it.
    """
    return f"""I am your Career counselling assistant!
    I will help you out related to your field where to study abroad and tell you
    about its requirements.Feel free to ask any query."""