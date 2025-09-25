import asyncio
import random
import aiomqtt
import os

# --- Simulation Settings ---
MQTT_BROKER_HOST = os.getenv("MQTT_BROKER_HOST", "localhost")
MQTT_BROKER_PORT = int(os.getenv("MQTT_BROKER_PORT", 1883))
RAW_DATA_TOPIC = "weather/station/raw"
NUM_DEVICES = 5

async def run_device(device_id: int):
    """
    This function represents a single virtual device.
    It will run indefinitely, sending a new reading every few seconds.
    """
    client_id = f"python-device-{device_id}"
    print(f"[{client_id}] Starting up...")

    try:
        # The connection logic now uses aiomqtt.Client
        # ** THE FIX IS ON THIS LINE: changed 'client_id' to 'identifier' **
        async with aiomqtt.Client(hostname=MQTT_BROKER_HOST, port=MQTT_BROKER_PORT, identifier=client_id) as client:
            print(f"[{client_id}] Connected to EMQX Broker at {MQTT_BROKER_HOST}.")
            while True:
                # 1. Simulate reading sensor data
                temp = round(random.uniform(20.0, 35.0), 2)
                humidity = round(random.uniform(40.0, 70.0), 2)

                # 2. Format data as a raw string
                payload = f"{temp},{humidity}"

                # 3. Publish data to the broker
                print(f"[{client_id}] Publishing: '{payload}' to topic '{RAW_DATA_TOPIC}'")
                await client.publish(RAW_DATA_TOPIC, payload, qos=1)

                # 4. Wait for a random interval
                sleep_interval = random.uniform(3, 8)
                await asyncio.sleep(sleep_interval)

    except Exception as e:
        print(f"[{client_id}] An error occurred: {e}. Stopping device.")


async def main():
    """
    The main function that creates and runs all virtual devices concurrently.
    """
    print(f"--- Starting {NUM_DEVICES} simulated devices ---")

    tasks = [
        asyncio.create_task(run_device(i)) for i in range(1, NUM_DEVICES + 1)
    ]

    await asyncio.gather(*tasks)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n--- Simulation stopped by user ---")
