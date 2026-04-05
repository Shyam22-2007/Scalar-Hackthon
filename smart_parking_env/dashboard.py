import streamlit as st
import asyncio
import time

from my_env_v4.env import MyEnvV4Env
from my_env_v4.models import Action
from r1_agent import QLearningAgent   # ✅ USING YOUR FILE

st.set_page_config(page_title="Smart Parking AI", layout="wide")

st.title("🚗 Smart Parking AI - Multi User + RL System")
st.markdown("### Intelligent Parking with Learning + Reservation + KPI")

NUM_USERS = 3

run = st.button("▶ Start Simulation")

if run:

    env = MyEnvV4Env()
    agent = QLearningAgent()

    slot_placeholder = st.empty()
    info_placeholder = st.empty()
    chart_placeholder = st.empty()

    async def simulate():
        result = await env.reset()

        rewards = []

        user_stats = {
            i: {"correct": 0, "wrong": 0, "distance": 0}
            for i in range(NUM_USERS)
        }

        total_steps = 0

        for step in range(1, 6):

            slots = result.observation.available_slots
            cols = slot_placeholder.columns(len(slots))

            chosen_slots = []
            reserved_slots = set()   # ✅ RESET EACH STEP

            # 👥 MULTI USER LOOP (WITH RL)
            for user_id in range(NUM_USERS):

                state = agent.get_state(slots)

                action_index = agent.choose_action(state)

                # ✅ SAFE INDEX (avoid crash)
                if action_index >= len(slots):
                    action_index = 0

                chosen = slots[action_index]

                # 🔒 CONFLICT FIX
                if chosen.slot_id in reserved_slots or chosen.is_occupied:
                    free_slots = [
                        s for s in slots
                        if not s.is_occupied and s.slot_id not in reserved_slots
                    ]

                    if free_slots:
                        chosen = min(free_slots, key=lambda x: x.distance)
                    else:
                        # fallback
                        remaining = [
                            s for s in slots if s.slot_id not in reserved_slots
                        ]
                        if remaining:
                            chosen = min(remaining, key=lambda x: x.distance)

                reserved_slots.add(chosen.slot_id)
                chosen_slots.append((user_id, chosen, state, action_index))

                total_steps += 1
                user_stats[user_id]["distance"] += chosen.distance

                if chosen.is_occupied:
                    user_stats[user_id]["wrong"] += 1
                else:
                    user_stats[user_id]["correct"] += 1

            # 🟦 SLOT UI
            for i, slot in enumerate(slots):
                with cols[i]:

                    selected_users = [
                        u for u, s, _, _ in chosen_slots if s.slot_id == slot.slot_id
                    ]

                    if selected_users:
                        st.markdown(
                            f"""
                            <div style="padding:15px; border-radius:10px; background-color:#4A90E2; color:white;">
                                <b>🚗 Slot {slot.slot_id}</b><br>
                                👥 Users: {selected_users}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                    elif slot.is_occupied:
                        st.markdown(
                            f"""
                            <div style="padding:15px; border-radius:10px; background-color:#FF4B4B; color:white;">
                                <b>🚫 Slot {slot.slot_id}</b><br>
                                Occupied
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                    else:
                        st.markdown(
                            f"""
                            <div style="padding:15px; border-radius:10px; background-color:#2ECC71; color:white;">
                                <b>🅿 Slot {slot.slot_id}</b><br>
                                Free
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

            # 📊 INFO
            info_placeholder.info(
                f"Step {step} → Allocations: {[ (u, s.slot_id) for u, s, _, _ in chosen_slots ]}"
            )

            # 🔹 APPLY ACTION + RL UPDATE
            for user_id, chosen, state, action_index in chosen_slots:

                action = Action(chosen_slot=chosen.slot_id)
                result = await env.step(action)

                reward = result.reward
                rewards.append(reward)

                next_state = agent.get_state(result.observation.available_slots)

                agent.update(state, action_index, reward, next_state)

            chart_placeholder.line_chart(rewards)

            time.sleep(1.2)

            if result.done:
                break

        # 📊 KPI
        total_correct = sum(u["correct"] for u in user_stats.values())
        total_wrong = sum(u["wrong"] for u in user_stats.values())
        total_distance = sum(u["distance"] for u in user_stats.values())

        success_rate = (total_correct / total_steps) * 100 if total_steps else 0
        avg_distance = total_distance / total_steps if total_steps else 0
        total_reward = sum(rewards)

        st.subheader("📊 KPI Dashboard")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("✅ Success Rate", f"{success_rate:.1f}%")
        col2.metric("📏 Avg Distance", f"{avg_distance:.2f}")
        col3.metric("❌ Wrong Selections", total_wrong)
        col4.metric("🏆 Total Reward", f"{total_reward:.2f}")

        # 👥 USER STATS
        st.subheader("👥 User Performance")

        for user_id, stats in user_stats.items():
            st.write(
                f"User {user_id} → ✅ {stats['correct']} | ❌ {stats['wrong']} | 📏 {stats['distance']:.2f}"
            )

        # 🧠 RL VIEW
        st.subheader("🧠 RL Learning (Q-Table Sample)")

        if agent.q_table:
            for i, (state, values) in enumerate(agent.q_table.items()):
                if i >= 3:
                    break
                st.write(f"State: {state}")
                st.write(f"Q-values: {values}")

        st.success("🚀 RL Simulation Completed")

        await env.close()

    asyncio.run(simulate())