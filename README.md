# ticket2pr-demo

The live demo target for [**Ticket2PR**](https://github.com/Hamzah-Muhammad/Ticket2PR) — an autonomous Claude Agent SDK coding agent that reads `agent-ready`-labeled GitHub issues and opens real pull requests to resolve them, without ever being allowed to touch `git` or `gh` itself.

This repo is deliberately tiny and deliberately broken. `utils.py` ships with two seeded bugs and one missing file, each filed as an issue the agent can pick up:

| Issue | Seeded problem | Agent's PR |
|---|---|---|
| [#1](https://github.com/Hamzah-Muhammad/ticket2pr-demo/issues/1) | `first_n()` returns one item fewer than asked (`items[:n - 1]`) | [PR #11](https://github.com/Hamzah-Muhammad/ticket2pr-demo/pull/11) |
| [#2](https://github.com/Hamzah-Muhammad/ticket2pr-demo/issues/2) | `divide()` lets a bare `ZeroDivisionError` escape instead of a clear error | [PR #12](https://github.com/Hamzah-Muhammad/ticket2pr-demo/pull/12) |
| [#3](https://github.com/Hamzah-Muhammad/ticket2pr-demo/issues/3) | No `LICENSE` file | [PR #10](https://github.com/Hamzah-Muhammad/ticket2pr-demo/pull/10) |

**The PRs are left open on purpose.** They are the exhibit: each one was authored end to end by the agent — branch, fix, test, commit, push, PR body — and is sitting where a human reviewer would find it. Merging them would fix the bugs and erase the demo. (The closed PRs #4–#9 are earlier runs from while Ticket2PR's orchestration bugs were being found and fixed — see its README's "Demo" section.)

## Running the tests

```
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python -m pytest
```

Expect failures on `main` — `test_first_n` fails until PR #11 lands. That failure is part of the setup: it let the agent, while working on issue #2, notice an unrelated red test and correctly leave it alone as out of scope.

## Re-running the demo yourself

Clone this repo as a sibling folder of Ticket2PR (`gh repo clone Hamzah-Muhammad/ticket2pr-demo` from the parent directory) — that's where Ticket2PR's `config.py` points by default — then from the Ticket2PR folder:

```
run.bat --dry-run
```

To make the agent open PRs against your own copy instead of this one, fork this repo, clone the fork, and pass `--target-repo` to that clone.
