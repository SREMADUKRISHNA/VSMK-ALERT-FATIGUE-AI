class ContextSwitchPenalty:
    """
    Models the cognitive cost of switching between different alert contexts.
    Research shows switching tasks reduces efficiency by 20-40%.
    """
    def __init__(self, decay_rate=0.9):
        self.penalty_accumulated = 0.0
        self.decay_rate = decay_rate
        self.base_penalty = 5.0 # Points per switch

    def calculate_penalty(self, current_alert_type, previous_alert_type):
        """
        Updates and returns the accumulated context switch penalty.
        """
        if previous_alert_type is None:
            return 0.0
            
        # Decay previous penalty (recovery)
        self.penalty_accumulated *= self.decay_rate
        
        # Add new penalty if switch occurred
        if current_alert_type != previous_alert_type:
            self.penalty_accumulated += self.base_penalty
            
        return min(self.penalty_accumulated, 100.0) # Cap at 100
