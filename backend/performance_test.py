import asyncio
import time
import math
import httpx

URL = "http://127.0.0.1:8000/suggestions/search"
REQUESTS = 20

PAYLOAD = {
    "query": "I cannot access my account because login is failing",
    "top_k": 3
}


async def send_request(client):
    start = time.perf_counter()

    response = await client.post(URL, json=PAYLOAD)
    response.raise_for_status()

    elapsed = time.perf_counter() - start
    return elapsed


async def main():
    timeout = httpx.Timeout(60.0)

    async with httpx.AsyncClient(timeout=timeout) as client:

        # Warm-up request
        await send_request(client)

        # Measure 20 requests
        latencies = await asyncio.gather(
            *[send_request(client) for _ in range(REQUESTS)]
        )

    latencies.sort()

    total_time = sum(latencies)
    average = total_time / REQUESTS

    p95_index = math.ceil(0.95 * REQUESTS) - 1
    p95 = latencies[p95_index]

    print("Total requests:", REQUESTS)
    print("Average latency:", round(average, 4), "seconds")
    print("Minimum latency:", round(latencies[0], 4), "seconds")
    print("Maximum latency:", round(latencies[-1], 4), "seconds")
    print("P95 latency:", round(p95, 4), "seconds")

    if p95 < 1.5:
        print("Performance requirement: PASSED")
    else:
        print("Performance requirement: NOT PASSED")


asyncio.run(main())