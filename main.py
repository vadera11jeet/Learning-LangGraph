import asyncio

from dotenv import load_dotenv

from llm import get_llm
from qa_bot import QuestionAnswerWorkflow


async def main() -> None:
    workflow = QuestionAnswerWorkflow(get_llm())
    print(await workflow.ask("Who is virat kohli?"))


if __name__ == "__main__":
    load_dotenv()
    asyncio.run(main())
