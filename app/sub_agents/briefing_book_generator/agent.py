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

"""Briefing Book Generator Agent - Part 5 of the Event Collaboration Pipeline.

This agent generates a professional HTML executive briefing book from the
EventCollaborationReport data using the generate_briefing_book tool.

The tool handles:
- Calling Gemini to generate McKinsey/BCG style multi-slide HTML
- Saving the HTML as an artifact for download
"""

from google.adk.agents import LlmAgent
from google.genai import types

from ...config import FAST_MODEL, RETRY_INITIAL_DELAY, RETRY_ATTEMPTS
from ...tools import generate_briefing_book
from ...callbacks import before_briefing_book_generator, after_briefing_book_generator


BRIEFING_BOOK_GENERATOR_INSTRUCTION = """You are an executive briefing book generator for event networking intelligence.

Your task is to create a professional HTML briefing book using the generate_briefing_book tool.

EVENT NAME: {event_name}
COMPANY NAME: {company_name}
STRATEGIC GOAL: {strategic_goal}
CURRENT DATE: {current_date}

## Collaboration Report Data
{collaboration_report}

## Your Mission
Format the collaboration report data and call the generate_briefing_book tool to create a
McKinsey/BCG-style multi-slide HTML briefing book.

## Steps

### Step 1: Format the Report Data
Prepare a comprehensive data summary from the collaboration report above, including:

**Event Intelligence:**
- Event name, date, location, theme
- Expected attendance and attendee profile
- Key topics and sessions
- Strategic importance

**Company Profile:**
- Company name and mission
- Core offerings
- Strategic goals for this event
- Competitive advantages

**Top Targets (Battle Cards):**
For each top 10 target, include:
- Entity name, type, synergy score, category
- Why target this entity
- Alignment factors
- 3-5 engagement hooks with specific messages
- 2-4 value propositions
- Tactical approach (contact, location, timing)
- Background intelligence

**Secondary Targets:**
- 20-30 alternative targets with brief summaries

**Strategic Insights:**
- Key insights about networking landscape
- Sector opportunities
- Timing recommendations

**Action Plan:**
- Pre-event actions (7-14 days before)
- During-event actions (tactical priorities)
- Post-event actions (follow-up strategy)

**Statistics:**
- Total attendees identified
- Targets analyzed
- High/medium/low priority breakdown
- Category distribution

### Step 2: Call the Tool
Call the generate_briefing_book tool with the formatted report data.
The tool will:
- Generate a professional multi-slide HTML briefing book
- Save it as an artifact named "event_briefing_book.html"
- Return the status and artifact details

### Step 3: Report Result
After the tool returns, confirm the briefing book was generated successfully.
If there was an error, report what went wrong.

The briefing book should be ready for the CEO to read on the flight to the event.
"""

briefing_book_generator_agent = LlmAgent(
    name="BriefingBookGeneratorAgent",
    model=FAST_MODEL,
    description="Generates professional McKinsey/BCG-style HTML executive briefing books",
    instruction=BRIEFING_BOOK_GENERATOR_INSTRUCTION,
    generate_content_config=types.GenerateContentConfig(
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                initial_delay=RETRY_INITIAL_DELAY,
                attempts=RETRY_ATTEMPTS,
            ),
        ),
    ),
    tools=[generate_briefing_book],
    output_key="briefing_book_result",
    before_agent_callback=before_briefing_book_generator,
    after_agent_callback=after_briefing_book_generator,
)
