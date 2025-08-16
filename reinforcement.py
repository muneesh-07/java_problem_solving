import numpy as np
import gymnasium as gym
import time

# Create Maze Environment
env = gym.make("FrozenLake-v1", is_slippery=False)  # deterministic maze
n_states = env.observation_space.n
n_actions = env.action_space.n

# Initialize Q-table
q_table = np.zeros((n_states, n_actions))

# Hyperparameters
alpha = 0.8
gamma = 0.95
epsilon = 1.0
epsilon_decay = 0.995
epsilon_min = 0.01
episodes = 2000
max_steps = 100

# Training
for episode in range(episodes):
    state, _ = env.reset()
    done = False

    for _ in range(max_steps):
        # Choose action: explore or exploit
        if np.random.uniform(0, 1) < epsilon:
            action = env.action_space.sample()
        else:
            action = np.argmax(q_table[state])

        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated

        # Update Q-table
        q_table[state][action] += alpha * (
            reward + gamma * np.max(q_table[next_state]) - q_table[state][action]
        )

        state = next_state
        if done:
            break

    epsilon = max(epsilon * epsilon_decay, epsilon_min)

print("✅ Agent trained to navigate the maze!")

