# SSR mock backend (Next.js and similar)

`page.route()` cannot intercept requests made by the server during SSR. Integration and
visual suites therefore need a tiny HTTP stub (plain Node `http` server) listening on the
internal backend URL the frontend uses server-side (e.g. `INTERNAL_URL=http://localhost:<STUB_PORT>`).

## Rules

1. **Unknown routes return 404, not `{}`.** A client hook that does `data ?? []` only falls
   back when `data` is `undefined`. A `{}` body bypasses the fallback and crashes with
   `"x.map is not a function"`. With 404, the fetcher throws → `data` stays `undefined` →
   the fallback runs.
2. **List routes called during SSR are mapped explicitly to `[]`.** Keep them in one table
   (e.g. `SSR_ROUTES`), with a comment naming the hook that needs each one. Support prefix
   matching for collection routes with IDs.
3. **Settings/bootstrap routes return a complete valid object.** If the root layout fetches
   app settings server-side, a 404 there breaks every page. Return an object with every
   field the layout reads (types matching the real API).
4. **Start order matters.** Start the stub, wait until it answers, *then* start the
   frontend dev server. A dev server that compiles its first page while the stub is down
   boots in a broken state. Use a small sequential launcher script rather than a parallel
   `webServer: [stub, app]` array.
5. **Production-build CI**: if CI runs a standalone build, copy static assets and `public/`
   into the standalone output before tests.
6. **Stuck ports**: `reuseExistingServer: !process.env.CI` reuses local servers; if a port is
   stuck, kill it and wait a few seconds before re-running.

## Diagnosing failures right after `page.goto()`

1. `"x.map is not a function"` / `"x.filter is not a function"` → find the hook's API path
   and add it to the SSR route table as `[]`.
2. Settings fetch failed with 404 → bootstrap route missing from the stub.
3. "No item available" style empty states in a detail page → the page reads the **list**
   endpoint, not the detail endpoint; include the test object in the list fixture.
4. Generic "Application error" with no overlay → collect `page.on("console")` and
   `page.on("pageerror")` output to find the next hook receiving a bad shape.
