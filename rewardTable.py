import numpy as np
import random

class RewardTable():
    def __init__(self,num_states,num_actions,discountFactor,learningRate):
        self.num_states = num_states
        self.num_actions = num_actions
        self.discountFactor = discountFactor
        self.learningRate = learningRate

    def calculate_reward(self, role, action_name, near_body, near_player, current_event):
        """YOUR EXACT REWARD MATRIX POLICIES INTEGRATION"""
        reward = -1  # Universal life cycle step penalty to ensure processing efficiency
        round_over = False

        if role == "Crewmate":
            if action_name == "Do_Or_Fake_Tasks":
                reward += 10  # Matches your reward matrix rules exactly!
            elif action_name == "Fix_sabotage" and current_event == "Sabotage":
                reward += 10  # Matches your reward matrix rules exactly!
            elif action_name == "Report_Body" and near_body == True:
                reward += 100  # Compliance validation bonus
                round_over = True
            elif action_name == "Report_Body" and near_body == False:
                reward -= 50  # System resource misuse penalty

        elif role == "Imposter":
            if action_name == "Do_Or_Fake_Tasks":
                reward += -10  # Matches your penalty table entry exactly!
            elif action_name == "Fix_sabotage":
                reward += -1  # -1 Penalty for wasting steps
            elif action_name == "Eliminate_Crewmate" and near_player == "Normal":
                reward += 120  # Core exploit target hit
                round_over = True
            elif action_name == "Eliminate_Crewmate" and near_player == "Suspicious":
                reward -= 80  # Devastating detection penalty

        return reward, round_over