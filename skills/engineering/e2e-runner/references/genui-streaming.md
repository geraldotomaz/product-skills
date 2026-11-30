# Testing streamed chat and Generative UI

Generative UI = the assistant's response contains structured parts that the frontend
renders as components (a quiz card, a check-in form, a chart) instead of plain text.

## Principles

- Never assert exact model text. Assert on: the component rendered, its required fields,
  the number of items, events fired, the final DOM marker of a completed stream.
- Prefer **fixtures over live models** in integration/visual: feed recorded or hand-written
  stream packets through mocked routes. Keep a small number of real-model E2E smoke tests.
- Give every generative component a container `data-testid` and inner test ids for its
  interactive parts.

## Fixture shape

Mirror the real wire format exactly — a common bug is omitting the envelope. If the backend
stores a session's stream as an array of turns, each an array of packets with an envelope:

```ts
// Wrong — missing the envelope the renderer expects
packets: [[{ type: "generative_ui", component: "QuizCard", props: { /* … */ } }]]

// Right — envelope with turn index, payload under `obj`
packets: [[{ turn_index: 0, obj: { type: "generative_ui", component: "QuizCard", props: { /* … */ } } }]]
```

Read the frontend's packet types before writing a fixture; type the fixture with them so
the compiler catches drift.

## Streaming responses

Mock the streaming endpoint with a body containing several chunks (SSE `data:` lines or
newline-delimited JSON, matching the real protocol). Cover:

| Case | Assert |
|---|---|
| Normal stream | partial text/parts appear, then the "complete" marker; input re-enabled |
| Generative component mid-stream | placeholder/skeleton then the component; no crash on partial props |
| Missing optional fields | component renders with fallbacks (no `NaN`, no `undefined`) |
| Stream error mid-way | error state shown, retry available, partial content handled deliberately |
| User stops generation | stop control works; no further chunks rendered |
| Tool call in the stream | tool indicator appears and resolves |

`page.route()` fulfils the whole body at once; to test progressive rendering, either use a
stub server that writes chunks with delays, or assert on the final state plus the presence
of intermediate markers your renderer keeps.

## Wait strategy for interacting with a generative component

```ts
// 1. Wait for the outer container first (short-circuit if it never appears)
await page.getByTestId("quiz-card").waitFor({ timeout: 20_000 });

// 2. In dev mode, dismiss framework error overlays that capture pointer events
await dismissDevOverlay(page);

// 3. Interact with inner elements
await page.getByTestId("quiz-card-answer").fill("…");
```

Do not wait on an inner element with a long timeout: if the container never rendered, you
burn the whole timeout.

## Dev overlay helper (Next.js dev mode)

Hydration mismatches in dev mode can show an overlay that blocks clicks. A generic helper:

```ts
async function dismissDevOverlay(page: Page): Promise<void> {
  for (let i = 0; i < 3; i++) await page.keyboard.press("Escape");
  await page.evaluate(() => {
    ["nextjs-portal", "[data-nextjs-dialog-overlay]", "[data-nextjs-dialog]", "[data-nextjs-toast]"]
      .forEach((sel) => document.querySelectorAll(sel).forEach((el) => el.remove()));
  });
}
```

Use it only in visual specs or dev-server runs; production-build integration runs should not
need it — if they do, that is a real hydration bug to report.

## Flakiness specific to streaming

- Do not use `networkidle` as the signal — long-lived streams keep the network busy.
- Wait for a specific response (`page.waitForResponse`) or the completion marker.
- Run any spec touching streaming with `--repeat-each=5` before merging.
