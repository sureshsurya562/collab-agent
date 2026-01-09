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

"""Event briefing book HTML report generator tool."""

import os
import logging
from google.adk.tools import ToolContext
from google import genai
from google.genai import types

logger = logging.getLogger("EventCollaborationPipeline")


async def generate_briefing_book(report_data: str, tool_context: ToolContext) -> dict:
    """Generate a professional HTML briefing book for event networking.

    This tool uses Gemini to generate a professional multi-slide HTML briefing book
    styled like a McKinsey/BCG executive presentation, covering event intelligence,
    top targets with battle cards, and engagement strategies.

    Args:
        report_data: Complete event collaboration report data with battle cards
        tool_context: ADK ToolContext for saving artifacts

    Returns:
        dict: A dictionary containing:
            - status: "success" or "error"
            - message: Status message
            - artifact_filename: Name of saved artifact (if successful)
            - artifact_version: Version number of artifact (if successful)
            - html_length: Character count of generated HTML
            - error_message: Error details (if failed)
    """
    try:
        # Get API key
        api_key = os.environ.get("GOOGLE_API_KEY", "")
        if not api_key:
            return {
                "status": "error",
                "error_message": "GOOGLE_API_KEY not found in environment",
                "html_content": None,
            }

        # Initialize Gemini client
        client = genai.Client(api_key=api_key)

        # Create HTML generation prompt
        html_generation_prompt = f"""You are an executive presentation designer specializing in McKinsey/BCG style reports.

Generate a professional, multi-slide HTML briefing book for event networking intelligence.

# Report Data
{report_data}

# Requirements

Create a complete, self-contained HTML document with these slides:

## Slide 1: Executive Summary
- Event name, date, location
- Company attending and strategic goals
- Top 3 key insights
- Overall networking statistics

## Slide 2: Event Intelligence
- Event overview and significance
- Key themes and sessions
- Attendee profile
- Strategic importance for the company

## Slide 3-4: Top Priority Targets (Battle Cards)
For each of the top 5-8 targets, create detailed battle cards:
- Entity name and category
- Synergy score visualization (bar/gauge)
- Why this target matters
- Engagement hooks (3-4 specific conversation starters)
- Value propositions (2-3 what you offer them)
- Tactical approach (when/where to meet)

## Slide 5: Secondary Targets
- List of 10-15 medium-priority targets with brief summaries
- Categorized by type (Partners, Investors, Policy, etc.)
- Quick reference for opportunistic connections

## Slide 6: Strategic Insights & Opportunities
- Key insights about the networking landscape
- Sector-specific opportunities
- Timing recommendations
- Partnership model opportunities

## Slide 7: Action Plan
Three-phase timeline:
- Pre-Event Actions (what to do before)
- During Event Actions (tactical priorities at the event)
- Post-Event Actions (follow-up strategy)

# Design Requirements

- **Professional & Clean**: McKinsey blue/gray color scheme
- **Typography**: Sans-serif, hierarchical headers
- **Data Visualization**: Use CSS to create score bars, progress indicators
- **Layout**: Centered slides, consistent spacing
- **Print-Ready**: Optimized for PDF export
- **Modern CSS**: Flexbox/Grid for responsive layout
- **Icons**: Use Unicode symbols or CSS shapes (no external images)

# Color Palette
- Primary: #0066CC (McKinsey blue)
- Secondary: #555555 (dark gray)
- Accent: #00A4CC (light blue)
- Success: #28A745 (green)
- Warning: #FFC107 (amber)
- Background: #FFFFFF, #F8F9FA (light gray)

# HTML Structure
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Event Networking Briefing Book</title>
    <style>
        /* Professional McKinsey-style CSS */
        @media print {{
            .slide {{ page-break-after: always; }}
        }}
        /* ... complete styling ... */
    </style>
</head>
<body>
    <div class="slide" id="slide1">
        <!-- Executive Summary -->
    </div>
    <div class="slide" id="slide2">
        <!-- Event Intelligence -->
    </div>
    <!-- ... more slides ... -->
</body>
</html>
```

Generate the COMPLETE HTML code. Make it visually impressive and data-rich.
Include all content from the report data in a well-structured, easy-to-scan format.
"""

        # Call Gemini to generate HTML
        response = client.models.generate_content(
            model="gemini-2.5-pro",
            contents=html_generation_prompt,
        )

        # Extract HTML from response
        html_content = response.text

        # Clean up code fences if present
        if "```html" in html_content:
            html_content = html_content.split("```html")[1].split("```")[0].strip()
        elif "```" in html_content:
            html_content = html_content.split("```")[1].split("```")[0].strip()

        # Save as artifact with proper MIME type so it appears in ADK web UI
        html_artifact = types.Part.from_bytes(
            data=html_content.encode('utf-8'),
            mime_type="text/html"
        )
        artifact_filename = "briefing_book.html"

        version = await tool_context.save_artifact(
            filename=artifact_filename,
            artifact=html_artifact
        )

        # Also store in state for frontend display
        tool_context.state["briefing_book_html"] = html_content

        logger.info(f"Saved briefing book artifact: {artifact_filename} (version {version})")

        return {
            "status": "success",
            "message": f"Briefing book generated and saved as artifact '{artifact_filename}'",
            "artifact_filename": artifact_filename,
            "artifact_version": version,
            "html_length": len(html_content),
        }

    except Exception as e:
        logger.error(f"Failed to generate briefing book: {e}")
        return {
            "status": "error",
            "error_message": f"Failed to generate briefing book: {str(e)}",
        }
