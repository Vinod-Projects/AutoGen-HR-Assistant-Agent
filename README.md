# AutoGen HR Assistant Agent

A Python demonstration that uses Microsoft AutoGen and an OpenAI chat model to generate a five-line job description for a Junior Python Developer. The assistant's response is printed in the terminal and rendered as a PNG image named `hr_result.png`.

## Features

- Creates an AutoGen `AssistantAgent` configured as an HR assistant.
- Uses the `gpt-4o-mini` model through an OpenAI chat completion client.
- Sends a predefined HR prompt requesting a five-line, bullet-point job description.   
- Reads the API key securely from a local `.env` file.
- Extracts the final text response sent by the assistant.
- Saves the response to `hr_result.png` with a styled title, text wrapping, and padding.
- Prints both the generated response and the output image path.
- Always closes the model client after execution.

## How the Code Works

### `hr_agent.py`

This is the main entry point for the application.

1. `load_dotenv()` loads environment variables from a `.env` file.
2. `OpenAIChatCompletionClient(model="gpt-4o-mini")` creates the OpenAI model client.
3. `AssistantAgent` creates the HR assistant with:
   - the name `hr_assistant`,
   - the OpenAI model client, and
   - the system instruction `You are an HR assistant.`
4. `agent.run()` sends the following task to the agent:

   ```text
   Provide a 5-line job description for a Junior Python Developer in bullet points
   ```

5. The code reverses the returned message list and finds the last `TextMessage` produced by `hr_assistant`.
6. If no text response is found, the application raises a `RuntimeError`.
7. The response is printed to the terminal and passed to `save_result_as_image()`.
8. `hr_result.png` is written beside `hr_agent.py`, regardless of the directory from which the script is launched.
9. `asyncio.run(main())` starts the asynchronous application, and `model_client.close()` releases the model client in a `finally` block.

### `save_result_as_image.py`

This module contains `save_result_as_image(result, output_path)` and converts the generated text into an image.

- Creates a 1200-pixel-wide canvas.
- Applies 64 pixels of outer padding.
- Uses PIL/Pillow for text measurement and drawing.
- Wraps the response words so they fit within the available width.
- Calculates the required image height from the title and wrapped body text.
- Adds a light-gray background and a white rounded content panel.
- Draws the title `HR Assistant Result` and the assistant response.
- Saves the completed image to the supplied `output_path`.

## Project Structure

```text
AutoGen-HR-Assistant-Agent/
├── hr_agent.py                 # Creates and runs the AutoGen HR agent
├── save_result_as_image.py     # Wraps and renders text as a PNG image
├── hr_result.png               # Generated assistant response
├── requirements.txt            # Python dependencies
├── .gitignore                  # Files and directories ignored by Git
└── README.md                   # Project documentation
```

## Prerequisites

- Python 3.10 or later is recommended.
- An OpenAI API key with access to `gpt-4o-mini`.
- Internet access for API requests.

## Installation

### Windows

```powershell
py -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Do not commit the `.env` file or expose the API key in source code. The repository's `.gitignore` should exclude it; if `.env` is not already ignored, add:

```text
.env
```

## Run the Assistant

### Windows

```powershell
.\venv\Scripts\python.exe .\hr_agent.py
```

### macOS or Linux

```bash
python hr_agent.py
```

The program prints the generated job description in the terminal and creates:

```text
hr_result.png
```

## Dependencies

- `autogen-agentchat>=0.7,<1` — provides `AssistantAgent` and agent-chat messages.
- `autogen-ext[openai]>=0.7,<1` — provides the OpenAI model client integration.
- `Pillow>=10.1` — creates and saves the PNG result image.
- `python-dotenv>=1.0` — loads `OPENAI_API_KEY` from `.env`.

## Customization

The HR prompt is defined in `hr_agent.py`. It can be changed by editing the `task` value, for example:

```python
result = await agent.run(
    task="Create a job description for a Senior Python Developer"
)
```

The image appearance can be customized in `save_result_as_image.py` by changing the width, padding, colors, fonts, or title text.
