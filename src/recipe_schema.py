from pydantic import BaseModel, Field
from typing import List

class Recipe(BaseModel):
    dish_name: str = Field(description="Name of the dish")
    servings: int = Field(description="Number of servings this recipe makes")
    ingredients: List[str] = Field(description="Ingredients with quantities")
    steps: List[str] = Field(description="Step-by-step cooking instructions")
    fun_tip: str = Field(description="One practical cooking tip that makes this dish better")
    fun_facts: List[str] = Field(description="2-3 interesting, web-verified facts about the dish or its key ingredients")