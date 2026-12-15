import operator
from typing import Annotated, TypedDict

class State(TypedDict):
    task: str
    results: Annotated[list[str], operator.add]
    instructions: dict[str, str]
    iteractions: int
    answer: str