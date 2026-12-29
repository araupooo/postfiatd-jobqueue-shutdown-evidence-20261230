# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/xrpld/core/JobQueue.h:1-600 | `addJob` | add_job
- C02 | src/xrpld/core/JobQueue.h:1-600 | `isStopping` | is_stopping
- C03 | src/xrpld/core/JobQueue.h:1-600 | `Workers` | workers_pool
- C04 | src/xrpld/core/JobQueue.h:1-600 | `ClosureCounter` | closure_counter
- C05 | src/xrpld/core/JobQueue.h:1-600 | `yield` | coro_yield
- C06 | src/xrpld/core/JobQueue.h:1-600 | `post` | post_job
- C07 | src/xrpld/core/JobQueue.h:1-600 | `JobType` | job_type
- C08 | src/xrpld/core/JobQueue.h:1-600 | `JobQueue` | make_job_queue
- C09 | src/xrpld/core/JobQueue.h:1-600 | `Coro` | coro_jobs
- C10 | src/xrpld/core/JobQueue.h:1-600 | `resume` | coro_resume

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
