# Postfiatd Job Queue and Shutdown Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: job submission, typed jobs, workers, coroutine yield/resume, closure accounting, stopping/shutdown behavior in a synthetic queue. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic priority queue, not postfiatd execution or real threading. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow expected to fail.

## Claims

- C01: addJob enqueues typed work and returns whether it was accepted. Citation src/xrpld/core/JobQueue.h:1-600; harness case add_job.
- C02: isStopping lets callers avoid submitting new work during shutdown. Citation src/xrpld/core/JobQueue.h:1-600; harness case is_stopping.
- C03: Workers provides the thread pool abstraction executing queued jobs. Citation src/xrpld/core/JobQueue.h:1-600; harness case workers_pool.
- C04: ClosureCounter tracks outstanding closures for shutdown accounting. Citation src/xrpld/core/JobQueue.h:1-600; harness case closure_counter.
- C05: Coro yield suspends a coroutine job and requeues it for resumption. Citation src/xrpld/core/JobQueue.h:1-600; harness case coro_yield.
- C06: post schedules a function for asynchronous execution on the queue. Citation src/xrpld/core/JobQueue.h:1-600; harness case post_job.
- C07: JobType classifies jobs for prioritization and accounting. Citation src/xrpld/core/JobQueue.h:1-600; harness case job_type.
- C08: JobQueue constructs the queue with worker configuration. Citation src/xrpld/core/JobQueue.h:1-600; harness case make_job_queue.
- C09: Coro provides coroutine job execution with explicit resumption. Citation src/xrpld/core/JobQueue.h:1-600; harness case coro_jobs.
- C10: resume requeues a suspended coroutine closure. Citation src/xrpld/core/JobQueue.h:1-600; harness case coro_resume.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
