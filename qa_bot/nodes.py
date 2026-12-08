from langchain_core.language_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import BasePromptTemplate

from qa_bot.prompts import QA_PROMPT
from qa_bot.state import QuestionState


class AnswerQuestionNode:
    """Graph node that answers the state's question with an LLM."""

    def __init__(
        self, llm: BaseChatModel, prompt: BasePromptTemplate = QA_PROMPT
    ) -> None:
        # Built once here instead of on every call.
        self._chain = prompt | llm | StrOutputParser()

    async def __call__(self, state: QuestionState) -> dict[str, str]:
        answer = await self._chain.ainvoke({"question": state["question"]})
        return {"answer": answer}
