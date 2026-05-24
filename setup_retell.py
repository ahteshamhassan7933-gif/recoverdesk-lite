#!/usr/bin/env python3
"""Deploy a Sophie or Ben agent to your Retell account.

Usage:
  export RETELL_API_KEY=key_...
  python3 setup_retell.py --persona sophie --practice "Bright Smile Dental"
  python3 setup_retell.py --persona ben --firm "Carter Heating"
"""
import argparse
import json
import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).parent
BASE = "https://api.retellai.com"


def headers():
    key = os.environ.get("RETELL_API_KEY")
    if not key:
        sys.exit("Set RETELL_API_KEY env var first.")
    return {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}


def load_prompt(persona: str) -> str:
    f = ROOT / "prompts" / f"{'sophie_dental' if persona == 'sophie' else 'ben_heating'}.md"
    text = f.read_text()
    # extract block between triple-backticks
    return text.split("```", 2)[1].split("```")[0].strip()


def deploy(persona: str, name: str):
    prompt = load_prompt(persona)
    voice = "11labs-Maren" if persona == "sophie" else "11labs-Anthony"
    begin = (
        f"{name}, Sophie speaking — how can I help?"
        if persona == "sophie"
        else f"{name}, Ben speaking — how can I help?"
    )

    r = requests.post(f"{BASE}/create-retell-llm", headers=headers(), json={
        "model": "claude-4.6-sonnet",
        "model_temperature": 0.5,
        "general_prompt": prompt,
        "begin_message": begin,
    })
    r.raise_for_status()
    llm_id = r.json()["llm_id"]
    print(f"LLM: {llm_id}")

    r = requests.post(f"{BASE}/create-agent", headers=headers(), json={
        "agent_name": f"{persona}_{name.replace(' ', '_')}",
        "response_engine": {"type": "retell-llm", "llm_id": llm_id},
        "voice_id": voice,
        "voice_model": "eleven_turbo_v2_5",
        "voice_temperature": 0.42,
        "voice_speed": 1.0,
        "responsiveness": 1.0,
        "interruption_sensitivity": 0.65,
        "language": "en-GB",
    })
    r.raise_for_status()
    agent_id = r.json()["agent_id"]
    print(f"Agent: {agent_id}")
    print("\nAssign a UK Twilio number to this agent in the Retell dashboard.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--persona", choices=["sophie", "ben"], required=True)
    ap.add_argument("--name", required=True, help="Practice or firm name (used in begin_message)")
    args = ap.parse_args()
    deploy(args.persona, args.name)
