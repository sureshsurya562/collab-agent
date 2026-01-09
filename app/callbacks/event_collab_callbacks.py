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

"""Callbacks for Event Collaboration Pipeline.

This module provides before/after callbacks for each agent in the
Event Collaboration Pipeline. Callbacks handle:
- Logging stage transitions
- Tracking pipeline progress in state
- Saving artifacts (JSON report, HTML briefing book, ecosystem map)
"""

import base64
import json
import logging
from datetime import datetime
from typing import Optional

from google.adk.agents.callback_context import CallbackContext
from google.genai import types

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("EventCollaborationPipeline")


# ============================================================================
# BEFORE AGENT CALLBACKS
# ============================================================================

def before_event_context(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log start of event context research phase."""
    logger.info("=" * 60)
    logger.info("STAGE 1: EVENT CONTEXT - Starting")
    logger.info(f"  Event: {callback_context.state.get('event_name', 'Not set')}")
    logger.info(f"  Company: {callback_context.state.get('company_name', 'Not set')}")
    logger.info(f"  Goal: {callback_context.state.get('strategic_goal', 'Not specified')}")
    logger.info("=" * 60)

    # Set current date for state injection
    callback_context.state["current_date"] = datetime.now().strftime("%Y-%m-%d")
    callback_context.state["pipeline_stage"] = "event_context"

    return None


def before_attendee_discovery(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log start of attendee discovery phase."""
    logger.info("=" * 60)
    logger.info("STAGE 2: ATTENDEE DISCOVERY - Starting")
    logger.info("  Searching for speakers, sponsors, and participants...")
    logger.info("=" * 60)

    callback_context.state["current_date"] = datetime.now().strftime("%Y-%m-%d")
    callback_context.state["pipeline_stage"] = "attendee_discovery"

    return None


def before_synergy_engine(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log start of synergy analysis phase."""
    logger.info("=" * 60)
    logger.info("STAGE 3: SYNERGY ENGINE - Starting")
    logger.info("  Performing quantitative target analysis with Python...")
    logger.info("=" * 60)

    callback_context.state["current_date"] = datetime.now().strftime("%Y-%m-%d")
    callback_context.state["pipeline_stage"] = "synergy_analysis"

    return None


def before_relationship_strategist(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log start of relationship strategy phase."""
    logger.info("=" * 60)
    logger.info("STAGE 4: RELATIONSHIP STRATEGIST - Starting")
    logger.info("  Using extended reasoning to create battle cards...")
    logger.info("  Generating structured EventCollaborationReport...")
    logger.info("=" * 60)

    callback_context.state["current_date"] = datetime.now().strftime("%Y-%m-%d")
    callback_context.state["pipeline_stage"] = "relationship_strategy"

    return None


def before_briefing_book_generator(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log start of briefing book generation phase."""
    logger.info("=" * 60)
    logger.info("STAGE 5: BRIEFING BOOK GENERATION - Starting")
    logger.info("  Generating McKinsey/BCG style HTML briefing book...")
    logger.info("=" * 60)

    callback_context.state["current_date"] = datetime.now().strftime("%Y-%m-%d")
    callback_context.state["pipeline_stage"] = "briefing_book_generation"

    return None


def before_ecosystem_visualizer(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log start of ecosystem visualization phase."""
    logger.info("=" * 60)
    logger.info("STAGE 6: ECOSYSTEM VISUALIZATION - Starting")
    logger.info("  Generating network graph visualization...")
    logger.info("=" * 60)

    callback_context.state["current_date"] = datetime.now().strftime("%Y-%m-%d")
    callback_context.state["pipeline_stage"] = "ecosystem_visualization"

    return None


# ============================================================================
# AFTER AGENT CALLBACKS
# ============================================================================

def after_event_context(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log completion of event context research."""
    logger.info("STAGE 1: EVENT CONTEXT - Completed")
    logger.info("  ✓ Event intelligence gathered")
    logger.info("  ✓ Company profile researched")
    
    # Track stage completion
    stages = callback_context.state.get("stages_completed", [])
    stages.append("event_context")
    callback_context.state["stages_completed"] = stages

    return None


def after_attendee_discovery(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log completion of attendee discovery."""
    logger.info("STAGE 2: ATTENDEE DISCOVERY - Completed")
    logger.info("  ✓ Attendees discovered and cataloged")
    
    # Track stage completion
    stages = callback_context.state.get("stages_completed", [])
    stages.append("attendee_discovery")
    callback_context.state["stages_completed"] = stages

    return None


def after_synergy_engine(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log completion of synergy analysis."""
    logger.info("STAGE 3: SYNERGY ENGINE - Completed")
    logger.info("  ✓ Targets scored and ranked")
    
    # Track stage completion
    stages = callback_context.state.get("stages_completed", [])
    stages.append("synergy_analysis")
    callback_context.state["stages_completed"] = stages

    return None


def after_relationship_strategist(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log completion and save JSON artifact."""
    logger.info("STAGE 4: RELATIONSHIP STRATEGIST - Completed")
    
    report = callback_context.state.get("collaboration_report")
    
    if report:
        try:
            # Convert Pydantic model to dict if needed
            if hasattr(report, "model_dump"):
                report_dict = report.model_dump()
            elif hasattr(report, "dict"):
                report_dict = report.dict()
            else:
                report_dict = report
            
            # Save as JSON artifact using correct ADK API
            report_json = json.dumps(report_dict, indent=2, default=str)
            json_artifact = types.Part.from_bytes(
                data=report_json.encode('utf-8'),
                mime_type="application/json"
            )
            callback_context.save_artifact("collaboration_report.json", json_artifact)
            logger.info("  ✓ Saved artifact: collaboration_report.json")
            
        except Exception as e:
            logger.warning(f"  Failed to save JSON artifact: {e}")
    
    # Track stage completion
    stages = callback_context.state.get("stages_completed", [])
    stages.append("relationship_strategy")
    callback_context.state["stages_completed"] = stages

    return None


def after_briefing_book_generator(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log completion of briefing book generation.

    Note: The artifact is saved directly in the generate_briefing_book tool
    using tool_context.save_artifact(). This callback just logs completion.
    HTML files are not displayed inline in chat, only as downloadable artifacts.
    """
    logger.info("STAGE 5: BRIEFING BOOK GENERATION - Completed")
    logger.info("  (Artifact saved directly by generate_briefing_book tool)")
    logger.info("  📄 Download the briefing book from the Artifacts tab")
    
    # Track stage completion
    stages = callback_context.state.get("stages_completed", [])
    stages.append("briefing_book_generation")
    callback_context.state["stages_completed"] = stages

    return None


def after_ecosystem_visualizer(callback_context: CallbackContext) -> Optional[types.Content]:
    """Log completion and return inline image for chat display.

    Note: The artifact is saved directly in the generate_ecosystem_map tool
    using tool_context.save_artifact(). This callback returns the image inline.
    """
    logger.info("STAGE 6: ECOSYSTEM VISUALIZATION - Completed")
    logger.info("  (Artifact saved directly by generate_ecosystem_map tool)")
    
    # Track stage completion
    stages = callback_context.state.get("stages_completed", [])
    stages.append("ecosystem_visualization")
    callback_context.state["stages_completed"] = stages
    
    logger.info("=" * 60)
    logger.info("EVENT COLLABORATION PIPELINE - COMPLETED")
    logger.info(f"  Stages completed: {len(stages)}/6")
    logger.info("=" * 60)

    # Return the image inline for display in chat (retrieved from state)
    image_base64 = callback_context.state.get("ecosystem_map_base64")
    if image_base64 and image_base64.startswith("data:image/png;base64,"):
        try:
            import base64
            # Extract base64 data (remove data:image/png;base64, prefix)
            b64_data = image_base64.split(",")[1]
            image_bytes = base64.b64decode(b64_data)
            
            # Return as inline content for chat display
            image_part = types.Part.from_bytes(
                data=image_bytes,
                mime_type="image/png"
            )
            return types.Content(
                role="model",
                parts=[image_part]
            )
        except Exception as e:
            logger.warning(f"Failed to return inline image: {e}")
    
    return None
