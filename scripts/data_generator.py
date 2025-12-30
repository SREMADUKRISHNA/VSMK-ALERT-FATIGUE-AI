import pandas as pd
import numpy as np
import yaml
import os
from datetime import datetime, timedelta
import random

def load_config():
    with open("config/settings.yaml", "r") as f:
        return yaml.safe_load(f)

CONFIG = load_config()

def generate_analyst_shift(analyst_id, date, shift_start_hour=9):
    """
    Simulates a single shift for an analyst, introducing fatigue patterns.
    """
    shift_start = datetime.strptime(f"{date} {shift_start_hour}:00:00", "%Y-%m-%d %H:%M:%S")
    shift_duration = CONFIG['simulation']['shift_length_hours']
    shift_end = shift_start + timedelta(hours=shift_duration)
    
    current_time = shift_start
    records = []
    
    # Base parameters
    base_response_time = np.random.normal(120, 30) # seconds
    fatigue_factor = 0
    
    alert_types = ['Phishing', 'Malware', 'DDoS', 'Intrusion', 'DataExfiltration', 'PolicyViolation']
    last_alert_type = None
    
    while current_time < shift_end:
        # Inter-arrival time (Poisson process), decreases (higher load) or stays random
        # Simulate bursty periods
        is_burst = random.random() < 0.1
        if is_burst:
            inter_arrival = np.random.exponential(30) # Rapid fire (seconds)
        else:
            inter_arrival = np.random.exponential(300) # Normal (seconds)
            
        current_time += timedelta(seconds=inter_arrival)
        if current_time >= shift_end:
            break
            
        # Time into shift (0 to 1)
        time_into_shift = (current_time - shift_start).total_seconds() / (shift_duration * 3600)
        
        # FATIGUE SIMULATION LOGIC
        # Fatigue increases with time and cumulative load
        fatigue_factor = time_into_shift * 0.5 + (0.5 if is_burst else 0)
        
        # Alert Attributes
        alert_id = f"ALERT-{int(current_time.timestamp())}-{random.randint(1000,9999)}"
        alert_type = random.choice(alert_types)
        severity = random.choice(['Low', 'Medium', 'High', 'Critical'])
        
        # Context Switch Logic
        context_switch = 1 if last_alert_type and alert_type != last_alert_type else 0
        last_alert_type = alert_type
        
        # Response Time Degradation
        # Base + Fatigue Drift + Context Switch Penalty + Random Noise
        drift = fatigue_factor * 200  # Up to 200s extra delay by end of shift
        switch_penalty = context_switch * 30 # 30s penalty
        response_time = base_response_time + drift + switch_penalty + np.random.normal(0, 20)
        response_time = max(10, response_time) # Minimum 10s
        
        # Decision Error Probability
        # Increases with fatigue and bursts
        error_prob = 0.01 + (fatigue_factor * 0.15) + (0.1 if is_burst else 0)
        is_error = np.random.choice([0, 1], p=[1-error_prob, error_prob])
        
        decision = "Correct"
        if is_error:
            decision = random.choice(["FalsePositive", "FalseNegative", "MissedEscalation"])
            
        records.append({
            "timestamp": current_time,
            "analyst_id": analyst_id,
            "alert_id": alert_id,
            "alert_type": alert_type,
            "severity": severity,
            "response_time_sec": round(response_time, 2),
            "context_switch": context_switch,
            "is_burst_period": is_burst,
            "decision_outcome": decision,
            "is_error": is_error,
            "simulated_fatigue_level": round(fatigue_factor, 2) # For ground truth testing
        })
        
    return pd.DataFrame(records)

def main():
    print("Generating simulated SOC data...")
    all_data = []
    today = datetime.now().strftime("%Y-%m-%d")
    
    for i in range(1, CONFIG['simulation']['analysts'] + 1):
        analyst_id = f"ANALYST_{i:03d}"
        df = generate_analyst_shift(analyst_id, today)
        all_data.append(df)
        print(f"Generated {len(df)} alerts for {analyst_id}")
        
    full_df = pd.concat(all_data)
    
    # Save Raw
    os.makedirs("data/simulated", exist_ok=True)
    output_path = "data/simulated/soc_activity_log.csv"
    full_df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")

if __name__ == "__main__":
    main()
