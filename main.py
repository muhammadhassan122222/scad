from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio
import json
import random

app = FastAPI(title="CampusEats Order Status Spike")
orders = {order_id: "received" for order_id in range(1, 51)}
statuses = ["received", "cooking", "ready"]


async def simulator():
    while True:
        order_id = random.randint(1, 50)
        current_status = orders[order_id]
        if current_status != "ready":
            orders[order_id] = statuses[statuses.index(current_status) + 1]
        await asyncio.sleep(2)


@app.on_event("startup")
async def start_simulator():
    asyncio.create_task(simulator())


@app.get("/status/{order_id}")
def get_status(order_id: int):
    if order_id not in orders:
        return {"error": "Order not found"}
    return {"order_id": order_id, "status": orders[order_id]}


@app.get("/stream/{order_id}")
async def stream_status(order_id: int):
    if order_id not in orders:
        return {"error": "Order not found"}

    async def event_generator():
        previous_status = None
        while True:
            current_status = orders[order_id]
            if current_status != previous_status:
                event_data = json.dumps({
                    "order_id": order_id,
                    "status": current_status,
                })
                yield f"data: {event_data}\n\n"
                previous_status = current_status
            await asyncio.sleep(0.5)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
    )
