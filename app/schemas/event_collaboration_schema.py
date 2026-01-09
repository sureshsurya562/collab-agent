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

"""Pydantic schemas for Event Collaboration Intelligence Report structured output."""

from typing import List, Optional
from pydantic import BaseModel, Field


class EngagementHook(BaseModel):
    """Strategic conversation starter for a target."""

    hook_type: str = Field(description="Type of hook (e.g., 'Shared Interest', 'Problem-Solution', 'Mutual Connection')")
    message: str = Field(description="Specific conversation starter or opening line")
    context: str = Field(description="Background context explaining why this hook is relevant")


class ValueProposition(BaseModel):
    """What your company offers to the target."""

    value_type: str = Field(description="Type of value (e.g., 'Technology', 'Market Access', 'Investment', 'Talent')")
    description: str = Field(description="Detailed description of the value proposition")
    mutual_benefit: str = Field(description="How both parties benefit from this collaboration")


class BattleCard(BaseModel):
    """Complete engagement strategy for a high-priority target."""

    entity_name: str = Field(description="Name of the company or individual")
    entity_type: str = Field(description="Type (e.g., 'Company', 'Investor', 'Government Agency', 'Individual')")
    synergy_score: int = Field(description="Alignment score out of 100", ge=0, le=100)
    category: str = Field(description="Category (e.g., 'Potential Partner', 'Investor Target', 'Policy Ally', 'Competitor')")
    
    # Strategic context
    why_target: str = Field(description="Why this entity is a priority target")
    alignment_factors: List[str] = Field(description="Key factors that create alignment")
    
    # Engagement strategy
    hooks: List[EngagementHook] = Field(description="Conversation starters and hooks")
    value_propositions: List[ValueProposition] = Field(description="What you offer them")
    
    # Tactical details
    key_contact: Optional[str] = Field(default=None, description="Specific person to reach out to")
    session_attendance: Optional[str] = Field(default=None, description="Sessions they're speaking at or attending")
    meeting_location: Optional[str] = Field(default=None, description="Where to find them at the event")
    timing_strategy: str = Field(description="Best time/approach to connect (before, during, after event)")
    
    # Background intelligence
    recent_news: Optional[str] = Field(default=None, description="Recent news or developments about this entity")
    competitive_landscape: Optional[str] = Field(default=None, description="Their competitive position or challenges")


class AlternativeTarget(BaseModel):
    """Brief summary of secondary target."""

    entity_name: str = Field(description="Name of the company or individual")
    entity_type: str = Field(description="Type of entity")
    synergy_score: int = Field(description="Alignment score out of 100", ge=0, le=100)
    category: str = Field(description="Category of target")
    key_strength: str = Field(description="Main reason to engage")
    key_concern: str = Field(description="Main limitation or risk")
    why_secondary: str = Field(description="Why this is not a top priority")


class EventIntelligence(BaseModel):
    """Intelligence about the event itself."""

    event_name: str = Field(description="Full name of the event")
    event_date: str = Field(description="Date(s) of the event")
    location: str = Field(description="Physical location of the event")
    theme: str = Field(description="Main theme or focus of the event")
    key_topics: List[str] = Field(description="Key topics and sessions")
    expected_attendance: str = Field(description="Expected number of attendees")
    attendee_profile: str = Field(description="Profile of typical attendees (industries, roles)")
    strategic_importance: str = Field(description="Why this event matters for your company")


class CompanyProfile(BaseModel):
    """Profile of your company."""

    company_name: str = Field(description="Your company name")
    mission: str = Field(description="Company mission statement")
    core_offerings: List[str] = Field(description="Core products/services")
    target_markets: List[str] = Field(description="Target markets or industries")
    strategic_goals: List[str] = Field(description="Strategic goals for this event")
    competitive_advantages: List[str] = Field(description="Your unique strengths")


class NetworkingStatistics(BaseModel):
    """Overall statistics about the networking landscape."""

    total_attendees_identified: int = Field(description="Total number of attendees/companies identified")
    targets_analyzed: int = Field(description="Number of targets analyzed in depth")
    high_priority_targets: int = Field(description="Number of high-priority targets (synergy > 75)")
    medium_priority_targets: int = Field(description="Number of medium-priority targets (synergy 50-75)")
    
    # Category breakdown
    potential_partners: int = Field(description="Number of potential partners identified")
    investor_targets: int = Field(description="Number of potential investors")
    policy_connections: int = Field(description="Number of government/policy connections")
    competitors: int = Field(description="Number of competitors identified")
    
    # Sector distribution
    top_sectors: List[str] = Field(description="Top 5 sectors represented among targets")


class EventCollaborationReport(BaseModel):
    """Complete event networking intelligence report."""

    # Context
    event_intelligence: EventIntelligence = Field(description="Intelligence about the event")
    company_profile: CompanyProfile = Field(description="Your company profile")
    analysis_date: str = Field(description="Date of analysis")
    
    # Statistics
    statistics: NetworkingStatistics = Field(description="Overall networking statistics")
    
    # Priority targets
    top_10_targets: List[BattleCard] = Field(description="Top 10 highest-priority targets with battle cards")
    alternative_targets: List[AlternativeTarget] = Field(description="Secondary targets worth considering")
    
    # Strategic insights
    key_insights: List[str] = Field(description="Key strategic insights about the networking landscape")
    sector_opportunities: List[str] = Field(description="Opportunities by sector/industry")
    timing_recommendations: List[str] = Field(description="Recommendations about timing and approach")
    
    # Actionable next steps
    pre_event_actions: List[str] = Field(description="Actions to take before the event")
    during_event_actions: List[str] = Field(description="Actions to take during the event")
    post_event_actions: List[str] = Field(description="Actions to take after the event")
    
    # Methodology
    methodology_summary: str = Field(description="Summary of analysis methodology")
