# Runtime Architecture

Treat a local runtime as four separate layers:

1. Runtime API
   Exposes health, queue, claim, heartbeat, complete, fail, and run-status endpoints.
2. Queue state
   Stores pending runs, claimed runs, and lease or heartbeat state.
3. Local worker
   Polls for work, executes runs, renews leases, and reports terminal state.
4. Triggering surface
   Creates runs through chat, CLI, webhooks, schedulers, or connector routes.

Debug in this order:
- runtime reachability
- worker visibility
- queue movement
- claim path
- run lifecycle
- trigger-specific behavior

Interpret failures this way:
- Health fails: startup, bind, auth, or connectivity problem.
- Worker missing: registration, heartbeat, credential, or runtime URL problem.
- Worker visible but queue static: claim handler, polling loop, accepted-status check, or request blocking problem.
- Run claimed but never terminal: execution crash, stuck heartbeat, or missing complete/fail callback.
- Worker logs show progress but UI still shows queued: run-status endpoint or polling path problem.

Do not start with trigger logic if the runtime and worker path are not healthy.
