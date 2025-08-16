import numpy as np
import gymnasium as gym
import time

def train_agent(episodes=2000):
    env = gym.make("FrozenLake-v1", is_slippery=False)
    n_states = env.observation_space.n
    n_actions = env.action_space.n

    q_table = np.zeros((n_states, n_actions))

    alpha = 0.8
    gamma = 0.95
    epsilon = 1.0
    epsilon_decay = 0.995
    epsilon_min = 0.01
    max_steps = 100

    for episode in range(episodes):
        state, _ = env.reset()
        done = False

        for _ in range(max_steps):
            if np.random.rand() < epsilon:
                action = env.action_space.sample()
            else:
                action = np.argmax(q_table[state])

            next_state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated

            q_table[state][action] += alpha * (
                reward + gamma * np.max(q_table[next_state]) - q_table[state][action]
            )

            state = next_state
            if done:
                break

        epsilon = max(epsilon * epsilon_decay, epsilon_min)

    env.close()
    print("✅ Agent trained!")
    return q_table

def play_agent(q_table):
    env = gym.make("FrozenLake-v1", is_slippery=False, render_mode='human')
    state, _ = env.reset()
    done = False
    total_reward = 0

    while not done:
        time.sleep(0.8)  # ⏳ Adjust this to slow it down
        action = np.argmax(q_table[state])
        state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
        total_reward += reward

    env.close()
    print(f"🏁 Episode finished with reward: {total_reward}")

if __name__ == "__main__":
    q_table = train_agent()
    play_agent(q_table)
