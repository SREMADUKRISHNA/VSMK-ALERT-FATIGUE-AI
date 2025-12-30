from fastapi import APIRouter, Depends, HTTPException, Header
from api.schemas import AlertIngest, FatigueRequest, LiveAnalystInput, RecommendationResponse
from api.auth import get_current_user
from cognitive_engine.human_overload_detector import HumanOverloadDetector
from recommender.automation_recommender import AutomationRecommender
from analytics.feature_extractor import FeatureExtractor
from api.db import get_analyst, save_analyst_result, get_all_analysts
import pandas as pd
import os
import json

router = APIRouter()
overload_detector = HumanOverloadDetector()
auto_recommender = AutomationRecommender()
feature_extractor = FeatureExtractor()

# In-memory storage for demo purposes
# In prod, this would be a DB
DATA_STORE = []

@router.get("/admin/analysts", tags=["Admin"])
async def get_admin_analysts(authorization: str = Header(None)):
    # Simple Admin Check (matching the JS btoa("admin:admin"))
    if authorization != "Basic YWRtaW46YWRtaW4=": # admin:admin base64
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    analysts = get_all_analysts()
    # Parse recommendation JSON back to object for response if needed, 
    # but the UI might expect raw list. Let's return as is, but handle JSON string.
    for a in analysts:
        if isinstance(a['recommendation'], str):
            try:
                a['recommendation'] = json.loads(a['recommendation'])
            except:
                pass
    return analysts

@router.post("/ingest", tags=["Data"])
async def ingest_alert(alert: AlertIngest, user: str = Depends(get_current_user)):
    DATA_STORE.append(alert.model_dump())
    return {"status": "received", "count": len(DATA_STORE)}

@router.post("/analyze/live", response_model=RecommendationResponse, tags=["Analysis"])
async def analyze_live(input_data: LiveAnalystInput, user: str = Depends(get_current_user)):
    # 1. Enforce Uniqueness
    if get_analyst(input_data.analyst_id):
        raise HTTPException(status_code=409, detail="Analyst already exists")

    # Construct features from live input
    # Mapping human inputs to model features
    features = {
        "analyst_id": input_data.analyst_id,
        "velocity_alerts_per_hr": input_data.alerts_per_minute * 60,
        "avg_response_time_sec": input_data.avg_response_time_sec,
        "recent_error_rate": input_data.decision_error_count / 20.0, # Assuming window of 20
        "context_switch_ratio": input_data.context_switch_level,
        "shift_duration_hours": input_data.shift_duration_hours,
        # Dummy values for features not in form but needed by some internal logic if any
        "response_time_std": 10.0 
    }
    
    # Detect Fatigue
    result = overload_detector.analyze_fatigue(features)
    
    # Get Recs with Experience Context
    recs = auto_recommender.get_recommendations(result, experience_level=input_data.experience_level)
    
    # Generate Explanation
    reasons = []
    if features['velocity_alerts_per_hr'] > 40: reasons.append("High Volume")
    if features['recent_error_rate'] > 0.15: reasons.append("Elevated Error Rate")
    if features['context_switch_ratio'] > 0.6: reasons.append("Frequent Context Switching")
    if features['shift_duration_hours'] > 8: reasons.append("Extended Shift")
    if input_data.experience_level < 3 and result['cli_score'] > 50: reasons.append("Junior Analyst Stress")
    
    explanation = f"Score based on: {', '.join(reasons) if reasons else 'Normal Operations'}. " \
                  f"Experience Lvl {input_data.experience_level} factor applied."

    # Save to Database
    db_record = {
        "analyst_id": input_data.analyst_id,
        "experience_level": input_data.experience_level,
        "alerts_per_minute": input_data.alerts_per_minute,
        "avg_response_time_sec": input_data.avg_response_time_sec,
        "decision_error_count": input_data.decision_error_count,
        "context_switch_level": input_data.context_switch_level,
        "shift_duration_hours": input_data.shift_duration_hours,
        "cli_score": result['cli_score'],
        "fatigue_state": result['status'],
        "explanation": explanation,
        "recommendation": recs
    }
    save_analyst_result(db_record)

    return {
        "analyst_id": input_data.analyst_id,
        "cli_score": result['cli_score'],
        "status": result['status'],
        "explanation": explanation,
        "recommendations": recs
    }

@router.post("/analyze/fatigue", response_model=RecommendationResponse, tags=["Analysis"])
async def analyze_fatigue(request: FatigueRequest, user: str = Depends(get_current_user)):
    # 1. Load data for analyst (Simulated/Stored)
    # For this demo, we'll try to load from the simulated CSV if memory is empty
    # to show the "Project" working immediately
    
    analyst_id = request.analyst_id
    
    # Check if we have live data
    live_data = [d for d in DATA_STORE if d['analyst_id'] == analyst_id]
    
    if live_data:
        df = pd.DataFrame(live_data)
        # Mocking missing columns for the full pipeline if using simple ingest
        if 'response_time_sec' not in df.columns:
            df['response_time_sec'] = 120 # Default
            df['context_switch'] = 0
            df['is_error'] = 0
            df['decision_outcome'] = 'Correct'
    else:
        # Fallback to simulated data for demo
        try:
            full_sim = pd.read_csv("data/simulated/soc_activity_log.csv")
            full_sim['timestamp'] = pd.to_datetime(full_sim['timestamp'])
            df = full_sim[full_sim['analyst_id'] == analyst_id]
        except:
            df = pd.DataFrame()

    if df.empty:
        return {
            "analyst_id": analyst_id, 
            "cli_score": 0, 
            "status": "NO_DATA", 
            "recommendations": []
        }

    # 2. Extract Features
    features = feature_extractor.extract_features(df)
    
    # 3. Detect Fatigue
    result = overload_detector.analyze_fatigue(features)
    
    # 4. Get Recs
    recs = auto_recommender.get_recommendations(result)
    
    return {
        "analyst_id": analyst_id,
        "cli_score": result['cli_score'],
        "status": result['status'],
        "recommendations": recs
    }
