import asyncio
import websockets
import json

connected_clients = set()  # track everyone connected

async def handler(websocket):
    connected_clients.add(websocket)
    print(f"Client connected. Total: {len(connected_clients)}")

    try:
        async for message in websocket:
            data = json.loads(message)
            print(f"Received: {data}")

            # Broadcast to everyone EXCEPT the sender
            others = connected_clients - {websocket}
            if others:
                await asyncio.gather(
                    *[client.send(message) for client in others]
                )

    except websockets.exceptions.ConnectionClosed:
        pass  # client left cleanly

    finally:
        connected_clients.remove(websocket)
        print(f"Client left. Total: {len(connected_clients)}")

async def main():
    print("WebSocket server on ws://localhost:8765")
    async with websockets.serve(handler, "0.0.0.0", 8765):
        await asyncio.Future()  # run forever

asyncio.run(main())
