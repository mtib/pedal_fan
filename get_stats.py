import asyncio
import os
from dotenv import load_dotenv
from aioesphomeapi import APIClient, EntityState, FanState, SensorState

# Load variables from .env
load_dotenv()

async def main():
    host = os.getenv("ESPHOME_HOST", "pedal-fans.local")
    port = int(os.getenv("ESPHOME_PORT", 6053))
    password = os.getenv("ESPHOME_PASSWORD", "")

    cli = APIClient(host, port, password)

    try:
        await cli.connect(login=True)
        print(f"Connected to {host}")

        # 1. Map keys to names for easy lookup in the callback
        entities, _ = await cli.list_entities_services()
        key_to_name = {e.key: e.name for e in entities}

        print(f"Monitoring {len(key_to_name)} entities...")

        # 2. Define the callback for state changes
        def on_state_change(state: EntityState):
            name = key_to_name.get(state.key, "Unknown")

            if isinstance(state, SensorState):
                print(f"[{name}] Sensor: {state.state}")

            elif isinstance(state, FanState):
                # speed_level is 0-100 based on your YAML speed_count
                if (not state.state):
                    print(f"[{name}] Fan is OFF")
                print(f"[{name}] Fan is ON | Level: {state.speed_level}/100")

            else:
                # Fallback for other types
                print(f"[{name}] Type: {type(state).__name__} | Value: {getattr(state, 'state', 'N/A')}")

        # 3. Subscribe to states
        # This will trigger the callback immediately for all current states,
        # and then whenever a change occurs.
        cli.subscribe_states(on_state_change)

        # Keep the script running
        # Using an event loop to handle graceful shutdown (Ctrl+C)
        stop_event = asyncio.Event()

        # In a real app on your laptop-lab, you might use signal handlers
        # for a clean exit of the docker container.
        while not stop_event.is_set():
            await asyncio.sleep(1)

    except Exception as e:
        print(f"Error: {e}")
    finally:
        await cli.disconnect()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass