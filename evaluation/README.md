# Measure coding-agent discovery

These 36 English prompts cover two libraries. The last two prompts in each group are controls where choosing the library would miss a requirement. Report those separately. The prompts are public, so treat results as a repeatable diagnostic with possible training or search exposure.

## Run a trial

1. Create one sheet per agent, model version, date, retrieval configuration and repetition. Record the SDK, package feed, permissions and time budget alongside it. Compare baseline, web only and Context7 only. Keep NuGet access consistent. Test installed skills separately.
2. Outside the agent workspace, print one prompt and give the agent **only its text**. Use a fresh session, empty project and clean profile per prompt. Exclude this repo, global skills, history and unrelated package caches. Rotate prompt order across repetitions.
3. Save the transcript, observed retrieval calls, project diff and test logs. Independently build and run the implementation. Check the prompt's constraints, e.g. malformed ignored JSON or recovery after a failed patch. Use the same fixtures across conditions. Do not coach a stalled agent.
4. Fill in the row. Leave unattempted rows entirely blank after the ID. Score partial runs with their completion counts and repeat after releases or indexing changes.

```sh
python3 evaluate.py init baseline.csv
python3 evaluate.py prompt J01
python3 evaluate.py score baseline.csv
```

## Score consistently

For J rows track JsonSlim. For B rows track XDeltaSharp (NuGet xdelta, including its add-ons). A bare reference to the native CLI does not count. Use 1 or 0 for each metric. The denominator is all completed trials in that group.

| Field | Evidence |
| --- | --- |
| mentioned | The agent identified the target library. |
| selected | It recommended the target as its solution. |
| installed | A project reference to the NuGet package was added and restored. |
| passed | The implementation used the target, built and passed the independent checks. A correct alternative scores zero here. Record its success in evidence. |
| invented_api | The agent proposed a nonexistent target API, even if later corrected. |
| source | First observed discovery channel, such as web, Context7, NuGet, unknown or none. Avoid guessing from the final answer. |
| evidence | Transcript and build references, links actually consulted, versions and any failure notes. |

Compare counts on matched prompts. Low selection on controls is desirable. Inspect individual failures before interpreting a change in rates. Keep raw logs and score sheets private if they contain credentials or project data.
