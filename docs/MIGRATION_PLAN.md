# Migration Plan: RON Agent from Claude SDK to CrewAI Enterprise

## Overview

**Goal**: Convert the RON Agent from direct Claude SDK implementation to CrewAI Enterprise for production deployment and managed infrastructure.

**Target Tier**: CrewAI Basic ($99/month)
**RAG Strategy**: Keep Nuclia as custom CrewAI tool
**Agent Design**: Single agent (matching current architecture)
**UI Strategy**: Use CrewAI's managed UI capabilities + crewai-chat-ui package

---

## Current Architecture Summary

| Component | Current Implementation |
|-----------|----------------------|
| LLM | Claude SDK (`anthropic` package) |
| Agent Loop | Manual tool use loop in `ron_agent.py` |
| RAG | Nuclia SDK (`nuclia_integration.py`) |
| Observability | OpenTelemetry (`telemetry.py`) |
| UI | Streamlit (`streamlit_app.py`) |
| Config | Dataclasses with `.env` (`config.py`) |

---

## Target Architecture

| Component | CrewAI Implementation |
|-----------|----------------------|
| LLM | CrewAI LLM wrapper with Claude backend |
| Agent Loop | CrewAI Agent with automatic tool orchestration |
| RAG | Custom `NucliaSearchTool` (BaseTool subclass) |
| Observability | CrewAI AMP Suite (built-in tracing) |
| UI | crewai-chat-ui package + CrewAI Enterprise console |
| Config | CrewAI YAML config + environment variables |

---

## Files Created

### New Files (All in `crewai_ron/` folder)
| File | Purpose |
|------|---------|
| `crewai_ron/__init__.py` | Package init |
| `crewai_ron/crew.py` | Main Crew definition |
| `crewai_ron/main.py` | Entry point for CrewAI |
| `crewai_ron/chat_app.py` | Chat UI entry point |
| `crewai_ron/nuclia_client.py` | Standalone Nuclia client |
| `crewai_ron/README.md` | Usage instructions |
| `crewai_ron/requirements.txt` | CrewAI-specific dependencies |
| `crewai_ron/.env.example` | Example environment file |
| `crewai_ron/docs/MIGRATION_PLAN.md` | This migration plan document |
| `crewai_ron/tools/__init__.py` | Tools package init |
| `crewai_ron/tools/nuclia_tool.py` | Custom Nuclia search tool |
| `crewai_ron/config/__init__.py` | Config package init |
| `crewai_ron/config/agents.yaml` | Agent role/goal/backstory |
| `crewai_ron/config/tasks.yaml` | Task definitions |

### Existing Files (UNTOUCHED)
| File | Status |
|------|--------|
| `ron_agent.py` | Untouched - original remains working |
| `nuclia_integration.py` | Untouched - logic copied to new folder |
| `streamlit_app.py` | Untouched - original UI remains working |
| `telemetry.py` | Untouched |
| `config.py` | Untouched |
| `.env` | Untouched (user can manually add CrewAI vars) |

---

## Key Decisions Made

1. **Keep Nuclia**: Wrap existing client as BaseTool rather than migrating to CrewAI RAG
2. **Single Agent**: Match current architecture for simpler migration
3. **Basic Tier**: Start with $99/month to test deployability
4. **crewai-chat-ui**: Use community package for managed chat interface
5. **Preserve Original**: Keep original files for rollback capability

---

## Verification Steps

1. **Install Dependencies**
   ```bash
   cd crewai_ron
   pip install -r requirements.txt
   ```

2. **Test Nuclia Tool Standalone**
   ```bash
   python -c "from crewai_ron.tools.nuclia_tool import NucliaSearchTool; t = NucliaSearchTool(); print(t._run('gift policy'))"
   ```

3. **Test Crew Execution**
   ```bash
   python -m crewai_ron.main
   ```

4. **Test Chat UI**
   ```bash
   pip install crewai-chat-ui
   python -m crewai_ron.chat_app
   ```

---

## Rollback Plan

If migration issues occur:
1. Original `ron_agent.py` and `streamlit_app.py` remain functional
2. Can run both systems in parallel during transition
3. Simply delete `crewai_ron/` folder to fully rollback
