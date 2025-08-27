from my_agents.travel_agent import agent
from agents import Runner

print("Welcome to your helpful Agent!")
user_input=input("Ask your any query? ")
result=Runner.run_sync(agent,input=user_input)
print(result.final_output)