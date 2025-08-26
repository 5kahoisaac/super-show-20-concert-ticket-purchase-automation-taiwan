import os
from browser_use import Agent, ChatOpenAI
from dotenv import load_dotenv
import asyncio
import logging

# Configure logging
logging.basicConfig(filename='./ticket_purchase.log', level=logging.INFO, format='%(asctime)s - %(message)s')

# Load environment variables
load_dotenv()
TEST_MODE = os.getenv("TEST_MODE", "false").lower() == "true"
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("MODEL", 'deepseek/deepseek-chat-v3-0324:free')
MEMBER_ID = os.getenv("MEMBER_ID")

# Path to the prompt file
prompt_file_path = "./concert.prompt.md"

def task():
    try:
        # Open the Markdown file in read mode
        with open(prompt_file_path, 'r', encoding='utf-8') as file:
            markdown_content = file.read()

        MEMBER_ID
        # Prepend test mode message if TEST_MODE is True
        if TEST_MODE:
            test_mode_message = "Running in TEST MODE with modified navigation instructions for https://ticket-training-2.onrender.com.\n\n"
            logging.info("Test mode enabled: Prepending test mode message to task.")
            return markdown_content.replace("{{TEST_MODE_MESSAGE}}", test_mode_message).replace("{{MEMBER_ID}}", MEMBER_ID)
        else:
            logging.info("Running in non-test mode.")
            print("The task is running in non-test mode.")
            return markdown_content.replace("{{TEST_MODE_MESSAGE}}", "").replace("{{MEMBER_ID}}", MEMBER_ID)

    except FileNotFoundError:
        logging.error(f"Error: The file '{prompt_file_path}' was not found.")
        print(f"Error: The file '{prompt_file_path}' was not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading the prompt file: {e}")
        print(f"An error occurred: {e}")
        raise

async def main():
    # Initialize the OpenRouter client with model
    llm = ChatOpenAI(
      model=MODEL,
      base_url='https://openrouter.ai/api/v1',
      api_key=os.getenv('OPENROUTER_API_KEY'),
    )

    # Initialize the agent with the task
    agent = Agent(task=task(), llm=llm)

    # Run the agent
    try:
        result = await agent.run()
        logging.info(f"Task completed successfully: {result}")
        print("Task Result:", result)
    except Exception as e:
        logging.error(f"Error running agent: {e}")
        print(f"Error running agent: {e}")

if __name__ == "__main__":
    asyncio.run(main())