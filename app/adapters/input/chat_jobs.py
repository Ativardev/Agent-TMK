import asyncio
import time
import uuid
from typing import Dict, Optional

from app.applications.use_cases.process_content import process_content

# Jobs live in memory on the dyno, same as the conversation checkpointer.
JOB_TTL_SECONDS = 30 * 60

_jobs: Dict[str, dict] = {}
_tasks: set = set()


def _purge_expired() -> None:
    now = time.time()
    expired = [
        job_id
        for job_id, job in _jobs.items()
        if now - job["created_at"] > JOB_TTL_SECONDS
    ]
    for job_id in expired:
        _jobs.pop(job_id, None)


async def _run(job_id: str, payload: dict) -> None:
    job = _jobs.get(job_id)
    if job is None:
        return
    try:
        response = await process_content(payload)
        message = response.get("message") if isinstance(response, dict) else None
        if isinstance(message, str) and message.strip() and not message.startswith("🚨"):
            job["status"] = "done"
            job["data"] = response
        else:
            print(f"Chat job {job_id} failed:", message)
            job["status"] = "error"
    except Exception as e:
        print(f"Chat job {job_id} failed:", e)
        job["status"] = "error"


def create_job(payload: dict) -> str:
    _purge_expired()
    job_id = uuid.uuid4().hex
    _jobs[job_id] = {"status": "pending", "data": None, "created_at": time.time()}
    task = asyncio.create_task(_run(job_id, payload))
    _tasks.add(task)
    task.add_done_callback(_tasks.discard)
    return job_id


def get_job(job_id: str) -> Optional[dict]:
    return _jobs.get(job_id)
