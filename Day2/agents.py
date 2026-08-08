


from email.mime import message

from langchain_ollama import ChatOllama
from devops_tool import read_log_file, count_log_entries
from langchain_core.tools import tool
from langchain.agents import create_agent

llm=ChatOllama(
    model="llama3.2",
    base_url="http://localhost:11434",
    temperature=0, #degree fo randomness in the response.

)
@tool("analyze_logs", description="Analyze log file and count log entries by level")
def analyzer(log_content):
    """
    Analyze log file and count log entries by level."""
    log_counts = count_log_entries(log_content)
    return log_counts


## CREATING AN AGENT

TOOLS = [analyzer]
SYSTEM_PROMPT = '''As a DevOps Monitoring 
Assistant, I'll use my skills 
in log file analysis to 
identify trends and patterns 
that may indicate performance 
bottlenecks or errors in your 
system. Provide me with the 
log files and any relevant 
metadata (e.g., timestamp 
range, application/service 
name), and I'll help you:

1. Count log entries by log 
level (e.g., INFO, WARN, 
ERROR, FATAL)
2. Identify common error 
patterns and frequency
3. Determine potential causes 
for issues or performance 
degradation'''
agent = create_agent(
    model=llm,
    tools=[analyzer],
    system_prompt=SYSTEM_PROMPT,
   
)

question=input("Enter your question: ")
print("\nThinking...\n")
result = agent.invoke({
        "messages": [{"role": "user", "content": question}]
    })
print(result["messages"][-1].content) #basically the message is a dictionary and the last message is the 
#response from the agent. The content is the actual text of the response.