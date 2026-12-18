
import os
import time
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# ==========================================
# LOAD API KEYS SECURELY FROM .env
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GROQ_API_KEY or not TAVILY_API_KEY:
    raise ValueError(
        "Missing GROQ_API_KEY or TAVILY_API_KEY. "
        "Please check your .env file."
    )

# CrewAI / LiteLLM reads the Groq key from environment
os.environ["GROQ_API_KEY"] = GROQ_API_KEY

# ==========================================
# IMPORTS
# ==========================================

from crewai import Agent, Task, Crew
from crewai.tools import tool
from tavily import TavilyClient

# ==========================================
# TOOL: WEB SEARCH
# ==========================================

tavily = TavilyClient(api_key=TAVILY_API_KEY)

@tool("WebSearch")
def search_tool(query: str) -> str:
    """Search logistics information using Tavily."""

    response = tavily.search(
        query=query,
        max_results=2
    )

    results = []

    for r in response["results"]:
        results.append(
            f"{r['title']}\n{r['content']}\n{r['url']}"
        )

    return "\n\n".join(results)


# ==========================================
# LANGUAGE MODEL
# ==========================================

MODEL = "groq/llama-3.1-8b-instant"


# ==========================================
# AGENTS
# ==========================================

researcher = Agent(
    role="Researcher",
    goal="Find logistics information",
    backstory="Expert in web research",
    tools=[search_tool],
    llm=MODEL,
    verbose=False,
    max_iter=1
)

writer = Agent(
    role="Writer",
    goal="Write clear report",
    backstory="Professional report writer",
    llm=MODEL,
    verbose=False,
    max_iter=1
)


# ==========================================
# TASKS
# ==========================================

def create_tasks(query):

    research_task = Task(
        description=f"Find key information about: {query}",
        expected_output="Important facts and data",
        agent=researcher
    )

    report_task = Task(
        description=(
            "Write a short report with insights, "
            "trends, and conclusion"
        ),
        expected_output="Final structured report",
        agent=writer
    )

    return [research_task, report_task]


# ==========================================
# SAVE OUTPUT
# ==========================================

def save_to_txt(data):

    knowledge_file = BASE_DIR / "knowledge_base.txt"

    with open(knowledge_file, "a", encoding="utf-8") as f:
        f.write("\n\n====================\n")
        f.write(f"Date: {datetime.now()}\n")
        f.write(str(data))
        f.write("\n====================\n")


# ==========================================
# MAIN AGENT FUNCTION
# ==========================================

def run_agent(query):

    tasks = create_tasks(query)

    crew = Crew(
        agents=[researcher, writer],
        tasks=tasks,
        verbose=False
    )

    for attempt in range(3):

        try:
            result = crew.kickoff()

            final_output = str(result)

            save_to_txt(final_output)

            return final_output

        except Exception as e:

            if "rate_limit" in str(e).lower():

                print("Waiting due to rate limit...")

                time.sleep(20)

            else:

                return f"Error: {str(e)}"

    return "Too many requests. Try again after 1 minute."


# ==========================================
# CLI TEST
# ==========================================

if __name__ == "__main__":

    query = input("Enter your research query: ")

    print(run_agent(query))
