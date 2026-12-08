from typing import TypedDict, Annotated, List
import operator


class JokeState(TypedDict):

    jokes: Annotated[List[str], operator.add]
    max_iteration: int = 5
    iteration: int = 1
