# Assignment 3 — Code Projects (Q3 and Q4)

This repository contains the code spikes and Locust load-test files for:
- **Q3 — LibSeat:** synchronous booking confirmation (`/v1/bookings`) and queued confirmation (`/v2/bookings`).
- **Q4 — CampusEats:** polling (`/status/{order_id}`) and Server-Sent Events (`/stream/{order_id}`).

## Requirements

Python 3.10 or newer is recommended.

## Q3 — LibSeat

Open a terminal in `Q3_LibSeat` and install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload
```

In another terminal in the same folder, run one variant at a time.

Test synchronous variant (v1):

```bash
locust -f locustfile.py BookingV1User --host http://127.0.0.1:8000
```

Test queued variant (v2):

```bash
locust -f locustfile.py BookingV2User --host http://127.0.0.1:8000
```

In the Locust web page, enter the required user count and spawn rate. Run separate tests at 100 and 200 users, keeping other settings the same when comparing variants.

## Q4 — CampusEats

Open a terminal in `Q4_CampusEats` and install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload
```

Test polling in another terminal:

```bash
locust -f locust_polling.py --host http://127.0.0.1:8000
```

Test SSE in another terminal (stop the polling test first):

```bash
locust -f locust_sse.py --host http://127.0.0.1:8000
```

Run separate tests at 50, 100, and 200 users. Keep the spawn rate and run duration consistent when comparing polling and SSE.

## Manual API checks

Q3: `POST http://127.0.0.1:8000/v1/bookings` or `/v2/bookings` with JSON:

```json
{"student_id": 1, "seat_id": 10}
```

Q4: Open `http://127.0.0.1:8000/status/1` for polling. The SSE endpoint is `/stream/1`.

## Important limitations

These are classroom performance spikes, not production-ready booking systems. Q3 stores bookings in memory and does not enforce unique seat ownership or survive a restart. A real LibSeat system needs a database transaction or unique constraint to prevent double-booking. The Q3 queue is in-memory, so queued work can be lost if the process stops. Q4 uses an in-memory simulator; its status changes are simulated, not connected to a real order database.

## Tests and results

No benchmark results are included because p95 latency, failures, and request counts must be measured by running Locust on the target machine. Save Locust screenshots and record the actual results for each required user load in the assignment report.
