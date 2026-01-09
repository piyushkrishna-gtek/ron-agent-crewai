# CrewAI RON Agent

Virtual Integrity and Operational Efficiency Consultant powered by CrewAI.

This is the CrewAI Enterprise implementation of the RON agent, which helps employees navigate ethical dilemmas, compliance questions, and company policies.

## Features

- **Claude-powered**: Uses Anthropic's Claude as the LLM backend
- **Nuclia RAG**: Custom tool for knowledge base search with citation links
- **Multi-language**: Responds in the same language as the user's question
- **Policy Citations**: Includes source links for all policy guidance

## Quick Start

### 1. Install Dependencies

```bash
cd crewai_ron
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env with your API keys
# Or use the parent directory's .env file
```

Required environment variables:
- `ANTHROPIC_API_KEY` - Your Anthropic API key
- `NUCLIA_API_KEY` - Your Nuclia API key
- `NUCLIA_KB_ID` - Your Knowledge Box ID
- `NUCLIA_ACCOUNT_ID` - Your Nuclia account ID

### 3. Run the Agent

**CLI Mode (Interactive):**
```bash
python -m crewai_ron.main
```

**CLI Mode (Single Question):**
```bash
python -m crewai_ron.main "What are the gift acceptance limits?"
```

**Chat UI Mode:**
```bash
# First install the chat UI package
pip install crewai-chat-ui

# Run the chat interface
python -m crewai_ron.chat_app
```

## Project Structure

```
crewai_ron/
├── __init__.py           # Package init
├── crew.py               # Main Crew class definition
├── main.py               # CLI entry point
├── chat_app.py           # Chat UI entry point
├── nuclia_client.py      # Standalone Nuclia RAG client
├── requirements.txt      # Dependencies
├── .env.example          # Example environment file
├── README.md             # This file
│
├── tools/
│   ├── __init__.py
│   └── nuclia_tool.py    # Custom Nuclia search tool
│
├── config/
│   ├── __init__.py
│   ├── agents.yaml       # Agent definitions
│   └── tasks.yaml        # Task definitions
│
└── docs/
    └── MIGRATION_PLAN.md # Migration documentation
```

## Usage Examples

### Python API

```python
from crewai_ron.crew import run_crew

# Ask a policy question
response = run_crew("Can I accept a $100 gift from a vendor?")
print(response)
```

### Testing the Nuclia Tool

```python
from crewai_ron.tools.nuclia_tool import NucliaSearchTool

tool = NucliaSearchTool()
result = tool._run("gift acceptance policy")
print(result)
```

## Enterprise Deployment

To deploy to CrewAI Cloud:

```bash
# Install CrewAI CLI
pip install crewai[cli]

# Login to CrewAI
crewai login

# Deploy
crewai deploy
```

## Comparison with Original

| Feature | Original (`ron_agent.py`) | CrewAI (`crewai_ron/`) |
|---------|---------------------------|------------------------|
| Agent Loop | Manual tool use loop | CrewAI automatic orchestration |
| Configuration | Python dataclasses | YAML config files |
| Observability | OpenTelemetry/Jaeger | CrewAI AMP Suite |
| Deployment | Manual (Streamlit) | CrewAI Cloud |
| RAG | Nuclia SDK | Same (custom tool wrapper) |

## Rollback

The original implementation in the parent directory remains fully functional:

```bash
# Run original Streamlit app
cd ..
streamlit run streamlit_app.py
```
