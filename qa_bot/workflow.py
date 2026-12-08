from langchain_core.language_models import BaseChatModel
from langgraph.graph import END, START, StateGraph

from qa_bot.nodes import AnswerQuestionNode
from qa_bot.state import QuestionState


class QuestionAnswerWorkflow:
    """Compiles the question-answer graph once and runs questions through it."""

    ANSWER_NODE = "answer_question"

    def __init__(self, llm: BaseChatModel) -> None:
        graph = StateGraph(QuestionState)
        graph.add_node(self.ANSWER_NODE, AnswerQuestionNode(llm))
        graph.add_edge(START, self.ANSWER_NODE)
        graph.add_edge(self.ANSWER_NODE, END)
        self._app = graph.compile()

    async def ask(self, question: str) -> QuestionState:
        return await self._app.ainvoke({"question": question})

    async def ask_many(self, questions: list[str]) -> list[QuestionState]:
        """Answer several questions concurrently."""
        return await self._app.abatch([{"question": q} for q in questions])
