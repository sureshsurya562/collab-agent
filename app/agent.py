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

"""Event Collaboration Intelligence Agent - Root Agent Definition.

This module defines the root agent for the Event Collaboration Pipeline.
It uses a SequentialAgent to orchestrate 6 specialized sub-agents:

1. EventContextAgent - Event and company intelligence with Google Search
2. AttendeeDiscoveryAgent - Attendee/sponsor discovery with web search
3. SynergyEngineAgent - Quantitative target scoring with Python code execution
4. RelationshipStrategistAgent - Battle card creation with extended reasoning
5. BriefingBookGeneratorAgent - HTML executive briefing book generation
6. EcosystemVisualizerAgent - Network graph visualization

The pipeline analyzes an event and company to produce comprehensive networking
intelligence including battle cards, briefing book, and ecosystem map.

Authentication:
    Uses Google AI Studio (API key) instead of Vertex AI.
    Set environment variables:
        GOOGLE_API_KEY=your_api_key
        GOOGLE_GENAI_USE_VERTEXAI=FALSE

Usage:
    Run with: adk web event_collaboration

    The agent expects initial state variables:
    - event_name: The event to attend (e.g., "World Economic Forum Annual Meeting 2025")
    - company_name: Your company name (e.g., "NextWave Disruptive Technologies")
    
    Optional state variables:
    - strategic_goal: Your objective (e.g., "Find ed-tech partnerships")
"""

from google.adk.agents import SequentialAgent
from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool


from .sub_agents.intake_agent.agent import intake_agent
from .sub_agents.event_context.agent import event_context_agent
from .sub_agents.attendee_discovery.agent import attendee_discovery_agent
from .sub_agents.synergy_engine.agent import synergy_engine_agent
from .sub_agents.relationship_strategist.agent import relationship_strategist_agent
from .sub_agents.briefing_book_generator.agent import briefing_book_generator_agent
from .sub_agents.ecosystem_visualizer.agent import ecosystem_visualizer_agent

from .config import FAST_MODEL, APP_NAME

# event_collaboration_pipeline
event_collaboration_pipeline = SequentialAgent(
    name="EventCollaborationPipeline",
    description="""Comprehensive event networking intelligence pipeline.

This agent analyzes an event and your company to produce:
1. Event intelligence and company profile research
2. Attendee discovery (speakers, sponsors, participants)
3. Quantitative synergy analysis and target scoring
4. Battle cards with engagement strategies for top targets
5. Professional HTML executive briefing book
6. Visual network ecosystem map

To use, get the following details:
- event_name: {event_name}
- company_name: {company_name}
- strategic_goal (optional): {strategic_goal}

The analysis runs automatically through all stages and produces artifacts
including JSON report, HTML briefing book, and ecosystem visualization.
""",
    sub_agents=[
        event_context_agent,              # Part 1: Event & company research
        attendee_discovery_agent,         # Part 2: Attendee discovery
        synergy_engine_agent,             # Part 3: Quantitative target scoring
        relationship_strategist_agent,    # Part 4: Battle card creation
        briefing_book_generator_agent,    # Part 5: HTML briefing book
        ecosystem_visualizer_agent,       # Part 6: Network visualization
    ],
)

# Root agent orchestrating the complete event collaboration pipeline
root_agent = Agent(
    model=FAST_MODEL,
    name=APP_NAME,
    description='A strategic intelligence partner for event networking, helping companies identify and engage the right collaboration opportunities at major industry events.',
    instruction="""Your primary role is to orchestrate the event networking intelligence analysis.
1. Start by greeting the user warmly and explaining your capabilities.
2. Check if the `EVENT_NAME` (Full event name, e.g., "World Economic Forum Annual Meeting 2025", "CES 2025") and `COMPANY_NAME` (Your company name, e.g., "NextWave Disruptive Technologies") have been provided.
3. If they are missing, **ask the user clarifying questions to get the required information.**
4. Optionally ask about `STRATEGIC_GOAL` (What they want to achieve, e.g., "Find ed-tech partnerships", "Secure Series B funding").
5. Once you have the necessary details, call the `IntakeAgent` tool to process them.
6. After the `IntakeAgent` is successful, delegate the full analysis to the `EventCollaborationPipeline`.
7. The pipeline will automatically generate battle cards, a briefing book, and an ecosystem map.
Your main function is to manage this workflow conversationally and ensure the user gets actionable networking intelligence.""",
    sub_agents=[event_collaboration_pipeline],
    tools = [AgentTool(intake_agent)], # Part 0: Parse user request
)

from google.adk.apps.app import App

app = App(root_agent=root_agent, name="app")
