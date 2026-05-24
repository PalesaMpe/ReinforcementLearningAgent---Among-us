import pygame
import numpy as np
from utils.pathfinder import Pathfinder
class Spaceship:
    def __init__(self, visual_map_path, mask_map_path, width=1600, height=900):
        #visual and mask maps. player won't move on black
        self.raw_visual = pygame.image.load(visual_map_path).convert()
        self.image = pygame.transform.scale(self.raw_visual, (width, height))
        self.raw_mask_surface = pygame.image.load(mask_map_path).convert()
        self.mask_surface = pygame.transform.scale(self.raw_mask_surface, (width, height))
        self.wall_mask = pygame.mask.from_threshold(
            self.mask_surface,
            pygame.Color(0, 0, 0),
            (1, 1, 1)
        )
        w,h= self.wall_mask.get_size()

        array_2d = np.array([[self.wall_mask.get_at((x, y)) for y in range(height)] for x in range(width)])
        print(array_2d)
        self.pathfinding = Pathfinder(array_2d)
        self.width = width
        self.height = height

        self.task_progress =0
        self.roles = ["Crewmate","Imposter"]
        self.suspicion_levels = ["Low","Medium","High"]
        self.actions = ["Move_To_Next_Room", "Call_Meeting", "Report_Body", "Do_Or_Fake_Tasks","Fix_sabotage","Sabotage","Eliminate_Crewmate"]
        self.events = ["None","Sabotage","Emergency"]

        self.num_states = len(self.roles) * len(self.suspicion_levels) * len(self.events)
        self.num_actions = len(self.actions)

        self.room_coordinates = {
            "Cafeteria": (18, 5),
            "Electrical": (15, 18),
            "Admin": (27, 14),
            "Storage": (20, 17),
            "Navigation": (33, 5)
        }
        self.rooms = list(self.room_coordinates.keys())

    def reset(self):
        pass

    def get_pathfinding(self):
        return self.pathfinding

    def get_state_id(self, role, suspicion, event):
        r_idx = self.roles.index(role)
        s_idx = self.suspicion_levels.index(suspicion)
        e_idx = self.events.index(event)

        state_id = r_idx * len(self.suspicion_levels) * len(self.events) + s_idx * len(self.events) + e_idx

        return state_id

    def get_state(self, role, suspicion, event):
        r_idx = self.roles.index(role)
        s_idx = self.suspicion_levels.index(suspicion)
        e_idx = self.events.index(event)

        state_id = r_idx * len(self.suspicion_levels) * len(self.events) + s_idx * len(self.events) + e_idx

        return {
            "role": role,
            "suspicion_level": suspicion,
            "event": event,
            "state_id": state_id
        }


    def calculate_reward(self, role, action, near_body, near_player, current_event):
        reward = -1  # Universal life cycle step penalty to ensure processing efficiency
        round_over = False

        if role == "Crewmate":
            if action == "Do_Or_Fake_Tasks":
                reward += 10
            elif current_event == "Sabotage" and action == "Fix_sabotage":
                reward += 10
            elif action == "Report_Body" and near_body:
                reward += 50
                round_over = True
            elif action == "Report_Body" and not near_body:
                reward -= 50  # System resource misuse penalty

        elif role == "Imposter":
            if action == "Do_Or_Fake_Tasks":
                reward += -10
            elif action == "Fix_sabotage":
                reward += -1
            elif action == "Eliminate_Crewmate" and near_player == "Normal":
                reward += 120
            elif action == "Eliminate_Crewmate" and near_player == "Suspicious":
                reward -= 80

        return reward

    # def is_touching_black_wall(self, test_x, test_y):
    #     # Safety Check: If agent tries to leave the screen, treat it as hitting a wall
    #     if test_x < 0 or test_x >= self.width or test_y < 0 or test_y >= self.height:
    #         return True
    #
    #     # Get the bit value at this coordinate.
    #     # If it returns 1, the pixel is black (a wall!).
    #         # 2. Extract the color at the player's intended test spot
    #     pixel_color = self.mask_surface.get_at((int(test_x), int(test_y)))
    #     r, g, b = pixel_color.r, pixel_color.g, pixel_color.b
    #
    #         # --- TUNED RULE FOR COMPRESSED BLACK IMAGES ---
    #         # We raised the bar to 60. If R, G, and B are all below 60,
    #         # it is definitely part of your dark wall layout.
    #     if r < 60 and g < 60 and b < 60:
    #         return True  # Block the step completely!
    #     return False

    def draw(self, screen):
        # Draw the visual image cleanly starting at the top-left corner
        screen.blit(self.image, (0, 0))