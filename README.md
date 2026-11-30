# AutoGen-HR-Assistant-Agent

This project runs an AutoGen HR assistant and saves its response as `hr_result.png`.

On Windows, install dependencies and run the assistant with:

```powershell
py -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe .\hr_agent.py
```

Set your `OPENAI_API_KEY` in `.env` before running the assistant.
