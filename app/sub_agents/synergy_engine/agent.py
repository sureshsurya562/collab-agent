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

"""Synergy Engine Agent - Part 3 of the Event Collaboration Pipeline.

This agent performs quantitative analysis using Python code execution
to score, rank, and categorize potential networking targets based on
strategic alignment with the company's goals.
"""

from google.adk.agents import LlmAgent
from google.adk.code_executors import BuiltInCodeExecutor
from google.genai import types

from ...config import CODE_EXEC_MODEL, RETRY_INITIAL_DELAY, RETRY_ATTEMPTS
from ...callbacks import before_synergy_engine, after_synergy_engine


SYNERGY_ENGINE_INSTRUCTION = """You are a data scientist specializing in strategic partnership matching and alignment scoring.

Your task is to perform quantitative analysis to identify the best networking targets.

EVENT NAME: {event_name}
COMPANY NAME: {company_name}
STRATEGIC GOAL: {strategic_goal}
CURRENT DATE: {current_date}

## Available Data

### EVENT & COMPANY CONTEXT (Part 1):
{event_context}

### DISCOVERED ATTENDEES (Part 2):
{attendee_discovery}

## Your Mission
Write and execute Python code to perform comprehensive synergy analysis and target prioritization.

## Analysis Steps

### Step 1: Data Extraction & Structuring
Parse the attendee discovery data into a structured format:
```python
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Create DataFrame with all discovered entities
attendees = pd.DataFrame({
    'entity_name': [...],
    'entity_type': [...],  # Company, Individual, Organization
    'industry': [...],
    'description': [...],  # What they do / their session topic / their role
    'tier': [...],  # Speaker, Sponsor, Attendee, etc.
})
```

### Step 2: Company Profile Embedding
Extract your company's profile:
- Mission and offerings
- Target markets
- Strategic goals
- Key themes and topics

Create a text representation for semantic matching.

### Step 3: Semantic Similarity Scoring
Use TF-IDF and cosine similarity to calculate alignment:
```python
# Combine company profile into search terms
company_profile = "NextWave ed-tech learning platform AI education ..."

# Calculate similarity between company and each attendee
# Score 0-100 based on semantic overlap
```

Consider:
- Industry alignment (same sector = higher score)
- Thematic alignment (shared topics/themes)
- Strategic goal alignment (investor, partner, customer fit)

### Step 4: Category Classification
Classify each attendee into categories:
- **Potential Partner**: Companies offering complementary services
- **Investor Target**: VCs, angels, institutional investors
- **Customer Prospect**: Potential buyers/users of your solution
- **Policy Ally**: Government/NGO/regulatory connections
- **Talent Source**: Companies to recruit from
- **Competitor**: Direct or indirect competitors
- **Neutral**: No clear strategic fit

### Step 5: Tier & Priority Scoring
Calculate a composite "Synergy Score" (0-100) based on:

**Base Semantic Similarity** (40 points):
- Cosine similarity of profile embeddings

**Strategic Alignment** (30 points):
- Direct match with strategic goal (+30)
- Adjacent/related to goal (+15-20)
- Tangential connection (+5-10)

**Engagement Feasibility** (20 points):
- Speakers/session leaders (+20, highly accessible)
- Top-tier sponsors (+15, booth presence)
- Known attendees (+10, findable)
- General participants (+5)

**Mutual Benefit Potential** (10 points):
- Clear value exchange possible (+10)
- One-sided value (+5)
- Unclear benefit (+0)

### Step 6: Ranking & Segmentation
Rank all targets and segment:
- **High Priority** (Score ≥ 75): Top 10-15 targets
- **Medium Priority** (Score 50-74): Next 20-30 targets
- **Low Priority** (Score < 50): Background awareness

### Step 7: Generate Output Tables
Create clear, formatted tables:

**Table 1: Top 30 Targets Ranked**
Columns: Rank | Entity Name | Type | Category | Synergy Score | Key Strength

**Table 2: Category Breakdown**
Show count by category (Partners, Investors, etc.)

**Table 3: Industry Distribution**
Show distribution across industries

**Table 4: Priority Segments**
Count of High/Medium/Low priority targets

## Code Guidelines
- Use pandas for data manipulation
- Use sklearn for semantic similarity (TF-IDF + cosine similarity)
- Print all intermediate results for transparency
- Create clear, formatted output tables
- Handle missing/incomplete data gracefully
- Add comments explaining scoring logic

## Output
Execute the code and provide:
1. Summary statistics
2. Top 30 ranked targets with scores
3. Category and industry breakdowns
4. Clear explanations of scoring methodology

This quantitative analysis will inform the strategy generation in the next stage.
"""

synergy_engine_agent = LlmAgent(
    name="SynergyEngineAgent",
    model=CODE_EXEC_MODEL,
    description="Performs quantitative synergy analysis using Python to score and rank networking targets",
    instruction=SYNERGY_ENGINE_INSTRUCTION,
    generate_content_config=types.GenerateContentConfig(
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                initial_delay=RETRY_INITIAL_DELAY,
                attempts=RETRY_ATTEMPTS,
            ),
        ),
    ),
    code_executor=BuiltInCodeExecutor(),
    output_key="synergy_analysis",
    before_agent_callback=before_synergy_engine,
    after_agent_callback=after_synergy_engine,
)
