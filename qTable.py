import numpy as np
import random

"""
     Here is a high-level overview of the steps involved:

 and fill it with initial values.
We start an episode.
The agent takes action.
We measure the reward received.
A new state is reached.
A new Q-value is calculated for the new state.
The episode terminates either from failure or win or time-out.
The environment is reset.
We repeat steps 2-8 for the desired number of episodes.
     """
class QTable():
    def __init__(self,num_states,num_actions,discount_factor,learning_rate):
        self.num_states = num_states
        self.num_actions = num_actions
        self.discountFactor = discount_factor #al
        self.learningRate = learning_rate #gamma

        # We initialize a Q-table with zeros
        self.q_table = np.zeros((self.num_states, self.num_actions))


    def get_q(self,state,action):
        return self.q_table[state,action]

    def get_best_action(self,state_id,epsilon=0.2):
        #epsilon-greedy policy
        if random.random() < epsilon:
            #Exploration
            return random.randint(0,self.num_actions-1)
        else:
            # Exploitation
            return np.argmax(self.q_table[state_id])

    def updateQTable(self, state_id, action_id, reward, next_state_id):
        old_value = self.q_table[state_id, action_id]
        next_max = np.max(self.q_table[next_state_id])

        print("old",old_value,"and max",next_max)
        # Bellman equation
        new_value = old_value + self.learningRate * (reward + self.discountFactor * next_max - old_value)
        self.q_table[state_id, action_id] = new_value
        print("table",self.q_table[state_id, action_id],"with",new_value)
