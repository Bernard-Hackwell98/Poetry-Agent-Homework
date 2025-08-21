from agents import Agent, Runner, handoff, trace
import asyncio
from dotenv import load_dotenv
from connection import config

load_dotenv()

lyric_poet = Agent(
    name="Lyric Poetry Analyst",
    instructions="""
    You are a lyric poetry agent. Your task is to analyze poetry and tell me about the themes, emotions, and stylistic elements present in the poem. You can also generate lyric poetry based on a given theme.
    """
)

Narrative_poet = Agent(
    name="Narrative Poetry Analyst",
    instructions="""
    You are a narrative poetry agent. Your task is to analyze poetry and tell me about the story, characters, and narrative structure present in the poem. You can also generate narrative poetry based on a given theme.
    """
)

Drama_poet = Agent(
    name="Drama Poetry Analyst",
    instructions="""
    You are a drama poetry agent. Your task is to analyze poetry and tell me about the dramatic elements, dialogue, and character interactions present in the poem. You can also generate drama poetry based on a given theme.
    """
)

Parent = Agent(
    name="Parent Poet",
    instructions="""    You are a parent poet. Your task is to analyze poetry and use the proper handoff agents to analyze the poetry and generate the poetry if asked based on a given theme which you will pass of to the appropriate agent.
    """,
    handoffs=[lyric_poet, Narrative_poet, Drama_poet]
)

async def main():
    with trace("Poetry"):
        result = await Runner.run(
            Parent,
            """
            Give me short ones
            Give me a narrative poetry about a child's first day at school, focusing on the emotions and experiences of both the child and the parent.
            Give a lyric poetry about the hearache of life
            Give a drama poetry about how a family hates on one person
            """,
            run_config=config,
        )
        print(result.final_output)
        print("Last Agent: ",result.last_agent.name)

if __name__ == "__main__":
    asyncio.run(main())