# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Intake Agent - Extracts event name, company name, and strategic goals from user request.

This agent parses the user's natural language request and extracts the
required parameters (event_name, company_name, strategic_goal) into session state
for use by subsequent agents in the pipeline.
"""

from typing import Optional

from google.adk.agents import LlmAgent
from google.adk.agents.callback_context import CallbackContext
from google.genai import types
from pydantic import BaseModel, Field

from ...config import FAST_MODEL, RETRY_INITIAL_DELAY, RETRY_ATTEMPTS


class UserRequest(BaseModel):
    """Structured output for parsing user's event networking request."""

    event_name: str = Field(
        description="The full name of the event (e.g., 'World Economic Forum Annual Meeting 2025', 'CES 2025', 'Web Summit Lisbon')"
    )
    company_name: str = Field(
        description="The name of the company attending the event (e.g., 'NextWave Disruptive Technologies', 'Microsoft', 'OpenAI')"
    )
    strategic_goal: Optional[str] = Field(
        default=None,
        description="The strategic goal for attending (e.g., 'Expand ed-tech reach', 'Find Series B investors', 'Build policy partnerships')"
    )
    additional_context: Optional[str] = Field(
        default=None,
        description="Any additional context about the company, attendees, or objectives"
    )


def after_intake(callback_context: CallbackContext) -> Optional[types.Content]:
    """After intake, copy the parsed values to state for other agents."""
    parsed = callback_context.state.get("parsed_request", {})

    if isinstance(parsed, dict):
        # Extract values from parsed request
        callback_context.state["event_name"] = parsed.get("event_name", "")
        callback_context.state["company_name"] = parsed.get("company_name", "")
        callback_context.state["strategic_goal"] = parsed.get("strategic_goal", "")
        callback_context.state["additional_context"] = parsed.get("additional_context", "")
    elif hasattr(parsed, "event_name"):
        # Handle Pydantic model
        callback_context.state["event_name"] = parsed.event_name
        callback_context.state["company_name"] = parsed.company_name
        callback_context.state["strategic_goal"] = parsed.strategic_goal or ""
        callback_context.state["additional_context"] = parsed.additional_context or ""

    # Track intake stage completion
    stages = callback_context.state.get("stages_completed", [])
    stages.append("intake")
    callback_context.state["stages_completed"] = stages

    # Note: current_date is set in each agent's before_callback to ensure it's always available
    return None


INTAKE_INSTRUCTION = """You are a request parser for an event networking intelligence system.

Your task is to extract the event name, company name, and strategic goals from the user's request.

## Examples

User: "I'm attending the World Economic Forum in Davos. My company is NextWave Disruptive Technologies and we want to find ed-tech partnerships"
→ event_name: "World Economic Forum Annual Meeting 2025"
→ company_name: "NextWave Disruptive Technologies"
→ strategic_goal: "Find ed-tech partnerships"

User: "Our CEO is going to CES 2025, company is TechCorp, looking for Series B investors"
→ event_name: "CES 2025"
→ company_name: "TechCorp"
→ strategic_goal: "Find Series B investors"

User: "Web Summit Lisbon, we're DataFlow Inc, want to expand into European markets"
→ event_name: "Web Summit Lisbon"
→ company_name: "DataFlow Inc"
→ strategic_goal: "Expand into European markets"

User: "Going to Mobile World Congress with AISolutions to scout for AI talent and partners"
→ event_name: "Mobile World Congress"
→ company_name: "AISolutions"
→ strategic_goal: "Scout for AI talent and partners"

## Instructions
1. Extract the full event name (add year if mentioned or current year if clear)
2. Identify the company name
3. Extract any strategic goals, objectives, or what they want to achieve
4. Note any additional context about the company or event

If the user doesn't specify clear information, make a reasonable inference from context.
"""

intake_agent = LlmAgent(
    name="IntakeAgent",
    model=FAST_MODEL,
    description="Parses user request to extract event name, company name, and strategic goals",
    instruction=INTAKE_INSTRUCTION,
    generate_content_config=types.GenerateContentConfig(
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                initial_delay=RETRY_INITIAL_DELAY,
                attempts=RETRY_ATTEMPTS,
            ),
        ),
    ),
    output_schema=UserRequest,
    output_key="parsed_request",
    after_agent_callback=after_intake,
)
