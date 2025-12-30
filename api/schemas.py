from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class AlertIngest(BaseModel):
    id: str
    timestamp: datetime
    type: str
    severity: str
    analyst_id: str

class FatigueRequest(BaseModel):
    analyst_id: str

class LiveAnalystInput(BaseModel):
    analyst_id: str
    experience_level: int  # 1-5
    alerts_per_minute: float
    avg_response_time_sec: float
    decision_error_count: int
    shift_duration_hours: float
    context_switch_level: float = 0.5 # 0.0 to 1.0

class RecommendationResponse(BaseModel):
    analyst_id: str
    cli_score: float
    status: str
    explanation: Optional[str] = None
    recommendations: List[dict]
