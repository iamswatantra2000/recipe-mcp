from fastmcp import FastMCP
from langchain_anthropic import ChatAnthropic
from src.recipe_schema import Recipe

mcp = FastMCP("recipe-assistant")
llm = ChatAnthropic(model="claude-sonnet-4-6")
structured_llm = llm.with_structured_output(Recipe)

@mcp.tool()
def get_recipe(dish_name: str) -> dict:
    """Generate a full recipe for a given dish, including ingredients, steps,
    a cooking tip, and web-verified fun facts about the dish or its ingredients."""
    recipe = structured_llm.invoke(f"Generate a recipe for: {dish_name}")
    return recipe.model_dump()

