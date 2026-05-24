from pygame.sprite import Sprite

from sprite import Player
from qTable import QTable
from qTable import QTable
import pygame
from utils.pathfinder import Pathfinder
class Agent(Player):
    def __init__(self,spaceship,pos_x,pos_y,agent_id,is_alive,role="Crewmate"):
        super().__init__(pos_x,pos_y)
        self.agent_id = agent_id
        self.movement_speed = 3
        self.is_alive = is_alive
        self.role = role
        self.environment = spaceship
        self.is_busy = False
        self.current_action = "None"
        self.task_timer = 0
        # 2. REFACTOR: Reference lists directly out of the Environment (Single Source of Truth)
        self.roles = self.environment.roles
        self.suspicion_levels = self.environment.suspicion_levels
        self.events = self.environment.events
        self.actions = self.environment.actions

        self.num_states = self.environment.num_states
        self.num_actions = self.environment.num_actions
        self.path =[]
        self.direction = pygame.math.Vector2(0,0)
        self.qTable = QTable(self.num_states, self.num_actions,0.5,1.0)

        self.room_coordinates = {
            "Cafeteria": (579, 173),
            "Electrical": (250, 600),
            "Admin": (950, 550),
            "Storage": (600, 700),
            "Navigation": (1200, 350)
        }
        self.target_room = "Cafeteria"

    def evaluate(self, state_id, epsilon=0.2):
        #Agent chooses best action
        action_idx = self.qTable.get_best_action(state_id, epsilon)
        return action_idx

    def act(self,action,current_location, current_suspicion, current_event):

        next_location = current_location
        next_suspicion = current_suspicion
        next_event = current_event
        self.is_busy = True
        self.current_action = action
        rooms = list(self.room_coordinates.keys())
        # --- CASE 1: MOVING BETWEEN DEPARTMENTS ---
        if action == "Move_To_Next_Room":
            current_idx = rooms.index(current_location)
            next_idx = (current_idx + 1) % len(rooms)
            next_location = rooms[next_idx]
            self.target_room = rooms[next_idx]
            print(f"[MOVE] Agent {self.agent_id} moving to {next_location}")

        elif action == "Do_Or_Fake_Tasks":
            self.task_timer = 10
            if self.role == "Crewmate":
                next_suspicion = "Low"
                print(f"[TASK] Agent {self.agent_id} (Crewmate) completing task in {current_location}.")

            elif self.role == "Imposter":
                next_suspicion = "High"

        # --- CASE 3: SABOTAGE EVENT TRIGGER ---
        elif action == "Sabotage" and self.role == "Imposter":
            next_event = "Sabotage"
            print(f"[SABOTAGE] Agent {self.agent_id} sabotaging")
            self.is_busy = False

        # --- CASE 4: FIXING SYSTEM ISSUES ---
        elif action == "Fix_sabotage":
            if current_event == "Sabotage":
                next_event = "None"
                print(f"[FIX] Agent {self.agent_id} fixing sabotage")
            self.is_busy = False

        return {
            "role": self.role,
            "location":next_location,
            "suspicion_level":next_suspicion,
            "event":next_event}


    def update(self):
        super().update()

        if not self.is_busy:
            return

        if self.current_action in ["Move_To_Next_Room", "Call_Meeting"]:
            # If we were moving but the waypoint list is now empty...
            if not self.collision_rects:
                print(f"[ARRIVED] Agent {self.agent_id} reached {self.target_room}.")
                if self.current_action == "Call_Meeting":
                    print(f"[EMERGENCY] Agent {self.agent_id} called meeting")

                self.is_busy = False
                self.current_action = "None"


        elif self.current_action in ["Do_Or_Fake_Tasks", "Fix_sabotage"]:
            self.task_timer -= 1
            if self.task_timer <= 0:
                if self.current_action == "Do_Or_Fake_Tasks":
                    print(f"[COMPLETE] Agent {self.agent_id} finished their task.")
                elif self.current_action == "Fix_sabotage":
                    print(f"[RESTORED] Agent {self.agent_id} fixed sabotage")

                self.is_busy = False
                self.current_action = "None"


    def train(self):
        pass
