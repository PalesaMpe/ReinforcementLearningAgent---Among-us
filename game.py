import sys
import pygame
from agent import Agent
from environment import Spaceship
from sprite import sprites

pygame.init()
#setup
res = (1400, 800)
pygame.display.set_caption("Among us")
screen = pygame.display.set_mode(res)
clear_color = (30, 150, 50)
running = True
environment = Spaceship("assets/amongus.png", "assets/amongus_mask.png", width=1400, height=800)
# agent =Agent(environment, 613, 194,1, True,role="Crewmate")

agents = []

# Spawn 3 Crewmates with dynamically generated IDs (1, 2, 3)
for i in range(3):
    # We stagger their X starting positions slightly so they don't overlap completely
    new_agent = Agent(environment, 550 + (i * 40), 173, agent_id=i+1, is_alive=True, role="Crewmate")
    agents.append(new_agent)

# Spawn 1 Imposter (ID: 4)
imposter = Agent(environment, 579, 220, agent_id=4, is_alive=True, role="Imposter")
agents.append(imposter)

pathfinder = environment.get_pathfinding()
print("pathhhhh",pathfinder)
# Track live turning metrics for RL tracking
suspicion_state = "Low"
event_state = "None"
current_room = "Cafeteria"

"""
Initialize a Q-table with all zero values
Observe the current state
loop through:
    Choose an action a (explore vs exploit)
    execute action and receive reward r
    observe new state s'
    Update the Q-value for the state-action pair
"""

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    for agent in agents:
        if not agent.is_busy:
    #Observe the current state
            state_id = environment.get_state_id(agent.role, suspicion_state, event_state)
            action_idx = agent.evaluate(state_id, epsilon=0.15)
            print(f"State: {state_id}, Action: {action_idx}")
            action = environment.actions[action_idx]
            print(f"Action: {action}")
            new_state = agent.act(action, current_room, suspicion_state, event_state)
            reward = environment.calculate_reward(agent.role, action,False,"None", event_state) #to edit
            next_state_obj ={
                "state_id": environment.get_state_id(agent.role, new_state["suspicion_level"], new_state["event"]),
                "role": agent.role,
                "suspicion_level": new_state["suspicion_level"],
                "event": new_state["suspicion_level"],

            }
            agent.qTable.updateQTable(state_id, action_idx, reward, next_state_obj["state_id"])

            current_room = new_state["location"]
            suspicion_state = new_state["suspicion_level"]
            event_state = new_state["event"]
            if action == "Move_To_Next_Room":
                start_coord = agent.get_coord()
                target_coord = environment.room_coordinates[current_room]
                pathfinder.create_path(agent, start_coord, target_coord)


        agent.update()
    # Draw frame updates even while busy moving
    screen.fill(clear_color)
    environment.draw(screen)
    pathfinder.update(screen)

    for s in sprites:
        s.draw(screen)
    pygame.display.flip()
    pygame.time.delay(17)


    # for s in sprites:
    #     s.draw(screen)
    #
    # pathfinder.draw_path(screen)
    # pygame.display.flip()

    pygame.time.delay(60)

