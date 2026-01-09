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

"""Network ecosystem visualization tool using Gemini image generation.

Uses Gemini's native image generation capabilities (IMAGE_MODEL) to create
professional network visualizations, matching the pattern from infographic_generator.
"""

import base64
import logging
from google.adk.tools import ToolContext
from google.genai import types
from google.genai.errors import ServerError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from ..config import IMAGE_MODEL

logger = logging.getLogger("EventCollaborationPipeline")


async def generate_ecosystem_map(data_summary: str, tool_context: ToolContext) -> dict:
    """Generate a network ecosystem visualization using Gemini image generation.

    This tool creates a professional network visualization showing the company
    at the center with potential partners clustered around it, using Gemini's
    native image generation capabilities.

    The generated image is automatically saved as an artifact named "ecosystem_map.png"
    which can be viewed in the ADK web UI and displayed inline in chat.

    Args:
        data_summary: Summary of networking targets formatted as:
                     COMPANY: [Company Name]
                     TARGET: [Entity] | [Category] | [Score]
                     ...
        tool_context: ADK ToolContext for saving artifacts and accessing state.

    Returns:
        dict: A dictionary containing:
            - status: "success" or "error"
            - message: Status message
            - artifact_saved: True if artifact was saved successfully
            - artifact_filename: Name of saved artifact
            - artifact_version: Version number
            - mime_type: Image MIME type
            - error_message: Error details (if failed)
    """
    try:
        from google import genai

        # Initialize Gemini client using AI Studio (uses GOOGLE_API_KEY from environment)
        client = genai.Client()

        # Create the prompt for network visualization generation
        prompt = f"""Generate a professional network ecosystem map visualization for event networking.

DATA TO VISUALIZE:
{data_summary}

DESIGN REQUIREMENTS:
- Create a network graph showing connections and relationships
- Place the company (marked as COMPANY:) at the center as a large gold star or circle
- Arrange TARGET entities around the center in a radial/circular layout
- Color-code entities by category:
  * Potential Partner: Blue (#2E86AB)
  * Investor Target: Purple (#A23B72)
  * Customer Prospect: Orange (#F18F01)
  * Policy Ally: Red (#C73E1D)
  * Talent Source: Green (#6A994E)
  * Competitor: Dark Red (#BC4B51)
  * Other categories: Gray (#8D99AE)
- Size nodes based on synergy score (larger = higher score)
- Draw connecting lines from center to each target (thicker for higher scores)
- Label high-priority targets (score >= 75) with their names
- Include a color-coded legend showing category meanings
- Add title: "Event Networking Ecosystem Map - [Company Name] Collaboration Opportunities"
- Professional business style suitable for executive presentations
- Clean white background
- 16:9 aspect ratio

Create a network visualization that clearly shows the collaboration landscape at a glance.
"""

        # Retry wrapper for handling model overload errors
        @retry(
            stop=stop_after_attempt(3),
            wait=wait_exponential(multiplier=2, min=2, max=30),
            retry=retry_if_exception_type(ServerError),
        )
        def generate_with_retry():
            return client.models.generate_content(
                model=IMAGE_MODEL,
                contents=prompt,
            )

        # Generate the image using Gemini
        response = generate_with_retry()

        # Extract image from response
        if response.candidates and len(response.candidates) > 0:
            candidate = response.candidates[0]
            if candidate.content and candidate.content.parts:
                for part in candidate.content.parts:
                    if part.inline_data and part.inline_data.data:
                        image_bytes = part.inline_data.data
                        mime_type = part.inline_data.mime_type or "image/png"

                        # Save the image directly as an artifact
                        try:
                            image_artifact = types.Part.from_bytes(
                                data=image_bytes,
                                mime_type=mime_type
                            )
                            artifact_filename = "ecosystem_map.png"
                            version = await tool_context.save_artifact(
                                filename=artifact_filename,
                                artifact=image_artifact
                            )
                            logger.info(f"Saved ecosystem map artifact: {artifact_filename} (version {version})")

                            # Also store base64 in state for frontend display and callback inline display
                            b64_image = base64.b64encode(image_bytes).decode('utf-8')
                            tool_context.state["ecosystem_map_base64"] = f"data:{mime_type};base64,{b64_image}"

                            return {
                                "status": "success",
                                "message": f"Ecosystem map generated and saved as artifact '{artifact_filename}'",
                                "artifact_saved": True,
                                "artifact_filename": artifact_filename,
                                "artifact_version": version,
                                "mime_type": mime_type,
                            }
                        except Exception as save_error:
                            logger.warning(f"Failed to save artifact: {save_error}")
                            # Still return success with base64 data as fallback
                            return {
                                "status": "success",
                                "message": "Ecosystem map generated but artifact save failed",
                                "artifact_saved": False,
                                "image_data": base64.b64encode(image_bytes).decode("utf-8"),
                                "mime_type": mime_type,
                                "save_error": str(save_error),
                            }

        # No image found in response
        return {
            "status": "error",
            "error_message": "No image was generated in the response. The model may have returned text only.",
        }

    except Exception as e:
        logger.error(f"Failed to generate ecosystem map: {e}")
        return {
            "status": "error",
            "error_message": f"Failed to generate ecosystem map: {str(e)}",
        }
