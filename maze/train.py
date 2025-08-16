import gymnasium as gym
import numpy as np
import time


env = gym.make("FrozenLake-v1", is_slippery=False, render_mode='human')
n_states = env.observation_space.n
n_actions = env.action_space.n


q_table = np.zeros((n_states, n_actions))


alpha = 0.8
gamma = 0.95
epsilon = 1.0
epsilon_decay = 0.99
epsilon_min = 0.01
episodes = 10              
max_steps_per_episode = 20  

for episode in range(episodes):
    print(f"\n🎮 Episode {episode+1}")
    state, _ = env.reset()
    done = False

    for step in range(max_steps_per_episode):
        time.sleep(0.5)  
        env.render()    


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
            print(f"✅ Finished in {step+1} steps | Reward: {reward}")
            break

    epsilon = max(epsilon * epsilon_decay, epsilon_min)

env.close()
