import asyncio
from pathlib import Path

from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFont

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient

import save_result_as_image

# Load the API key from .env before creating the model client.
load_dotenv()

# This script demonstrates how to use the AssistantAgent to generate a job description for a Junior Python Developer and save the result as an image.
async def main() -> None:
    model_client = OpenAIChatCompletionClient(model="gpt-4o-mini")   #create a model client for the OpenAI GPT-4o-mini model
    agent = AssistantAgent(
        name="hr_assistant",                             #name of the agent
        model_client=model_client,                       #the model client to use for generating responses
        system_message="You are an HR assistant.",       #system message for the agent
    )
    try:
        # Run the HR task and retrieve the assistant's final text response.
        result = await agent.run(
            task=(
                "Provide a 5-line job description for a Junior Python Developer in bullet points"
            )                 #the task to be performed by the assistant agent
        )
        response = next(
            (
                message.content                                      #get the content of the last text message from the assistant
                for message in reversed(result.messages)             #iterate through the messages in reverse order to find the last text message
                if isinstance(message, TextMessage)                  #check if the message is a TextMessage
                and message.source == agent.name                     #check if the message was sent by the assistant agent
            ),
            None,
        )
        if response is None:
            raise RuntimeError("The HR assistant did not return a text response.")

        print(response)
        # Save the response as a PNG beside this script.
        output_path = Path(__file__).with_name("hr_result.png")
        save_result_as_image(response, output_path)
        print(f"Saved result image to {output_path}")
    finally:
        # Release the client even if the request or image creation fails.
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())  #when running in a script, use asyncio.run() to execute the main coroutine
