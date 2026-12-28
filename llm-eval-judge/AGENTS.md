# llm-eval-judge

Agent SDK project (`@grok/agent-sdk`). This file is
for coding agents editing the project. The served agent's prompt is
`bot/instructions.md`.

## Commands

```bash
npm install
npm test
npm run check
npx agent-sdk validate --dir .
npx agent-sdk eval --dir . --list
npx agent-sdk dev --dir .                  # playground
npx agent-sdk eval --dir . --tag smoke
npx agent-sdk eval --dir . --tag calibration
```

`dev` turns and `eval` runs need a Cursor credential (`agent-sdk login`).
Everything else works without one. Run the CLI under Node, never Bun.

## Behavior to preserve

- `bot/lib/scoring.ts` owns weights, floors, and the verdict. The model only
  picks the four scores. The rubric anchors are in `bot/instructions.md`.
- `tools: []` in `bot/agent.ts` is deliberate: judged text is untrusted. It
  also means the model cannot read skill files, so the rubric stays in the
  instructions.
- `bot/lib/github-gate.ts` limits GitHub turns to `ALLOWED_AUTHORS`, because
  the watched repository is public.
- `onPullRequest: () => null` is required. Without the hook, the channel
  answers every opened pull request.
- The GitHub channel posts the final message itself. A posting tool would
  post twice.
- Changing the rubric, scoring, or model means rerunning the calibration evals.

## Test the GitHub channel offline

With `npx agent-sdk serve --dir . --mode single --dev` running:

```bash
curl -s -X POST http://127.0.0.1:3000/v1/channels/github \
  -H 'content-type: application/json' -H 'x-github-event: issue_comment' \
  -d @fixtures/github/issue_comment.stranger.json   # expect not_dispatched
```

`issue_comment.owner.json` starts a session instead.

## Layout

- `bot/instructions.md` is the always-on prompt. Keep it short.
- `bot/tools/<name>.ts` is one tool per file. The filename is the tool name.
- `bot/lib/` is shared code. Never discovered.
- `evals/` is filesystem evals (`evals/evals.config.ts` required).
  Not `bot/evals/`. That path is ignored.

## Do not

- Grow host TypeScript for formatting, classification, or reply composition.
  That stays in instructions/skills. Host code owns auth, idempotency,
  evidence seeding, and side-effect gates.
- Add npm deps on a first cut. Stick to what `@grok/agent-sdk` already ships.
- Point `serve` at a parent folder during bring-up. It mounts every sibling.

## Pointers

- Package loop: `node_modules/@grok/agent-sdk/AGENTS.md`
- Skills: `node_modules/@grok/agent-sdk/skills/<name>/SKILL.md`. Read the one that fits the task first:
  `audit`, `cli`, `create-agent`, `debug`, `deploy`, `evals`, `framework-map`, `github`, `hillclimb`, `mcp-auth`, `migrate-v2`, `otel`, `setup-slack`, `setup-teams`, `verify`
- Docs: `npx @grok/agent-sdk docs`
- LLM docs index: `node_modules/@grok/agent-sdk/dist/docs/llms.txt`
