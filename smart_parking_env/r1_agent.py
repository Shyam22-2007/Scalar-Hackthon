import numpy as np
import random

class QLearningAgent:

    def __init__(self, num_slots=5):
        self.num_slots = num_slots
        self.q_table = {}
        self.alpha = 0.1
        self.gamma = 0.9
        self.epsilon = 0.2

    def get_state(self, slots):
        return tuple([
            (1 if s.is_occupied else 0, round(s.distance, 1))
            for s in slots
        ])

    def choose_action(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, self.num_slots - 1)

        if state not in self.q_table:
            self.q_table[state] = np.zeros(self.num_slots)

        return int(np.argmax(self.q_table[state]))

    def update(self, state, action, reward, next_state):

        if state not in self.q_table:
            self.q_table[state] = np.zeros(self.num_slots)

        if next_state not in self.q_table:
            self.q_table[next_state] = np.zeros(self.num_slots)

        best_next = np.max(self.q_table[next_state])

        self.q_table[state][action] += self.alpha * (
            reward + self.gamma * best_next - self.q_table[state][action]
        )