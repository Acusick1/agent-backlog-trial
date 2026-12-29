# Shared backlog

- **Merging**: automatic. Once a pull request is ready, GitHub merges it when the required checks pass: `gh pr merge <number> --auto --squash`.
- **Traces**: agents' sessions are recorded in Phoenix at `http://127.0.0.1:6126`, project `agent-backlog-trial`, with the settings in `traces.json`. To read what a session on a ticket did, with `PHOENIX_HOST=http://127.0.0.1:6126` set:
  1. Find its id: `npx -y @arizeai/phoenix-cli api graphql '{ getProjectByName(name: "agent-backlog-trial") { spans(first: 50, filterCondition: "'"'agent/<id>' in attributes['hook']['tool_input']['command']"'") { edges { node { startTime trace { session { sessionId } } } } } } }'`
     `agent/1` also matches `agent/12`, so check the commands you read name this ticket.
  2. Read it: `npx -y @arizeai/phoenix-cli span list --project agent-backlog-trial --attribute "session.id:<session id>" --limit 500 --format raw --no-progress`. Commands are in `hook.tool_input`, and results in `gen_ai.tool.call.result`.
