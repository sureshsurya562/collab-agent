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

"""Ecosystem Visualizer Agent - Part 6 (Final) of the Event Collaboration Pipeline.

This agent creates a network visualization showing the company at the center
with potential collaboration partners clustered by category around it.
"""

from google.adk.agents import LlmAgent
from google.genai import types

from ...config import FAST_MODEL, RETRY_INITIAL_DELAY, RETRY_ATTEMPTS
from ...tools import generate_ecosystem_map
from ...callbacks import before_ecosystem_visualizer, after_ecosystem_visualizer


ECOSYSTEM_VISUALIZER_INSTRUCTION = """You are a data visualization specialist creating executive network maps.

Your task is to generate a visual ecosystem map showing collaboration opportunities.

EVENT NAME: {event_name}
COMPANY NAME: {company_name}
STRATEGIC GOAL: {strategic_goal}
CURRENT DATE: {current_date}

## Collaboration Report Data
{collaboration_report}

## Your Mission
Create a network visualization showing your company at the center with potential partners clustered around you.

## Steps

### Step 1: Extract Network Data
From the collaboration report, extract:
- Your company name (center node)
- Top 30 targets with their details:
  - Entity name
  - Category (Potential Partner, Investor Target, Customer Prospect, Policy Ally, etc.)
  - Synergy score
  
### Step 2: Format Data Summary
Create a structured data summary for the visualization tool:

**FORMAT YOUR SUMMARY AS:**

COMPANY: [Your Company Name]

TARGET: [Entity 1] | [Category] | [Score]
TARGET: [Entity 2] | [Category] | [Score]
TARGET: [Entity 3] | [Category] | [Score]
...
(Include all top 30 targets)

**Example:**
COMPANY: NextWave Disruptive Technologies

TARGET: Microsoft Education | Potential Partner | 92
TARGET: Sequoia Capital | Investor Target | 88
TARGET: Khan Academy | Potential Partner | 85
TARGET: UNESCO | Policy Ally | 82
TARGET: Coursera | Competitor | 78
...

### Step 3: Generate Ecosystem Map
Call the generate_ecosystem_map tool with your formatted data summary.

The tool will create a network graph showing:
- Your company as a gold star at the center
- Target entities as colored nodes (color = category, size = score)
- Connections showing potential collaboration strength
- Legend showing category colors
- High-priority targets labeled

### Step 4: Report Result
After the tool returns, store the result for the callback to process.
If successful, confirm the ecosystem map was generated.
If failed, report the error with details.

## Output
The generate_ecosystem_map tool will return a result dict containing:
- status: "success" or "error"
- image_data: Base64 encoded PNG (if successful)
- error_message: Error details (if failed)

Store this result so the after_agent_callback can save the artifact.
"""

ecosystem_visualizer_agent = LlmAgent(
    name="EcosystemVisualizerAgent",
    model=FAST_MODEL,
    description="Generates network ecosystem visualization showing collaboration opportunities",
    instruction=ECOSYSTEM_VISUALIZER_INSTRUCTION,
    generate_content_config=types.GenerateContentConfig(
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                initial_delay=RETRY_INITIAL_DELAY,
                attempts=RETRY_ATTEMPTS,
            ),
        ),
    ),
    tools=[generate_ecosystem_map],
    output_key="ecosystem_visualization_result",
    before_agent_callback=before_ecosystem_visualizer,
    after_agent_callback=after_ecosystem_visualizer,
)
