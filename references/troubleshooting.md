# Troubleshooting Patterns

## Symptom: run stays queued, worker appears online

Likely causes:
- worker polls, but claim requests fail
- claim logic rejects the current run status
- runtime URL, port, or auth is wrong on the worker side
- the request that created the run blocks the process that must serve claim requests

Check:
- health endpoint
- worker status endpoint
- local queue endpoint
- runtime logs around claim attempts
- worker logs around poll and claim failures

## Symptom: queue looks stuck, but worker logs show execution

Likely causes:
- run-status endpoint fails
- UI or caller polls the wrong run ID
- terminal state is written, but the reader path crashes or returns stale data

Check:
- run detail endpoint
- history endpoint
- runtime logs for reader-path exceptions
- UI polling or caller retry logs

## Symptom: worker claims runs, but nothing reaches terminal state

Likely causes:
- execution handler crashes after claim
- completion or failure callback never fires
- heartbeat stops and the lease expires
- caller times out while the worker is still active

Check:
- worker execution logs
- heartbeat endpoint activity
- complete and fail endpoint activity
- lease timeout settings

## Symptom: direct local runs work, connector-triggered runs do not

Likely causes:
- connector metadata is missing or malformed
- routing selects the wrong execution target
- connector credentials are absent in the run context

Check:
- run metadata
- routing decision
- connector-specific logs
- direct-run versus connector-run payload differences

## Symptom: startup works once, then fails after restart

Likely causes:
- stale pid files or lock files
- stale listeners or sockets
- startup order is wrong
- health checks declare readiness too early
- bind or permission failure during restart

Check:
- process table
- listening ports
- startup logs
- supervisor or launcher state

## Practical Order

1. Confirm runtime reachability.
2. Confirm at least one fresh worker.
3. Confirm queue state changes.
4. Confirm claims succeed.
5. Confirm terminal status is written and readable.
6. Only then inspect connector-specific behavior.
