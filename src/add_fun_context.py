from langchain_tavily import TavilySearch
from fastmcp import FastMCP
from langchain_anthropic import ChatAnthropic
from src.recipe_schema import Recipe

from dotenv import load_dotenv

load_dotenv()

search_tool = TavilySearch(max_results=3)

mcp = FastMCP("recipe-assistant")
llm = ChatAnthropic(model="claude-sonnet-4-6")
structured_llm = llm.with_structured_output(Recipe)


@mcp.tool()
def get_recipe(dish_name: str) -> dict:
    """Generate a full recipe for a given dish, including ingredients, steps,
    a cooking tip, and web-verified fun facts about the dish or its ingredients."""
    search_results = search_tool.invoke({"query": f"interesting facts about {dish_name} history origin"})
    facts_context = "\n".join(r["content"] for r in search_results["results"])

    recipe = structured_llm.invoke(
        f"Generate a recipe for: {dish_name}\n\n"
        f"Use ONLY this verified context for the fun_facts field:\n{facts_context}"
    )
    return recipe.model_dump()