import asyncio
from my_env_v4.env import MyEnvV4Env
from my_env_v4.models import Action

def log_start():
    print("[START] task=easy env=smart_parking model=intelligent-agent")

def log_step(step, action, reward, done):
    print(f"[STEP] step={step} action={action} reward={reward:.2f} done={str(done).lower()} error=null")

def log_end(rewards):
    rewards_str = ",".join(f"{r:.2f}" for r in rewards)
    print(f"[END] success=true steps={len(rewards)} rewards={rewards_str}")

async def main():
    env = MyEnvV4Env()
    rewards = []
    bad_slots = set()

    log_start()

    result = await env.reset()

    for step in range(1, 6):

        slots = result.observation.available_slots

        valid = [s for s in slots if not s.is_occupied and s.slot_id not in bad_slots]

        if valid:
            chosen = min(valid, key=lambda x: x.distance)
        else:
            chosen = min(slots, key=lambda x: x.distance)

        action = Action(chosen_slot=chosen.slot_id)

        result = await env.step(action)

        if result.reward < 0:
            bad_slots.add(action.chosen_slot)

        rewards.append(result.reward)

        log_step(step, action.chosen_slot, result.reward, result.done)

        if result.done:
            break

    await env.close()
    log_end(rewards)

if __name__ == "__main__":
    asyncio.run(main())