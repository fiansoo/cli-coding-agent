# CLI Coding Agent

A Python command-line agent that uses OpenRouter to inspect and edit a small calculator project. Give it a prompt, and the model can request tools to list files, read or write text, and run Python scripts. The CLI feeds each tool result back to the model until it returns a final answer or reaches the 20-iteration limit.

## Quick start

You'll need Python 3.14, [uv](https://docs.astral.sh/uv/), and an [OpenRouter API key](https://openrouter.ai/keys).

```bash
git clone https://github.com/fiansoo/cli-coding-agent.git
cd cli-coding-agent
uv sync --locked
```

Create a `.env` file in the repository root with your key. Git ignores this file.

```dotenv
OPENROUTER_API_KEY=your_key_here
```

From the repository root, try a read-only prompt or ask the agent to run the calculator's tests.

```bash
uv run --locked main.py "Read pkg/calculator.py and explain how it evaluates expressions."
uv run --locked main.py --verbose "Run tests.py and summarize the result."
```

The CLI uses the `openrouter/free` model route through the OpenAI Python SDK. `--verbose` prints token usage, tool arguments, and tool results.

## How it works

| Component | Role |
| --- | --- |
| [`main.py`](main.py) | Parses the prompt, sends chat requests to OpenRouter, and runs the tool loop. |
| [`call_function.py`](call_function.py) | Registers tool schemas, dispatches tool calls, and supplies `./calculator` as the working directory. |
| [`functions/`](functions/) | Lists directory entries, reads up to 10,000 characters of a text file, writes text files, and runs Python scripts with a 30-second timeout. |
| [`calculator/`](calculator/) | Provides a sample application with arithmetic tests. |

Use the CLI with trusted code in a disposable checkout. The current tool path checks provide basic scoping. Python subprocesses run with the local user's permissions and inherit the CLI's environment, so the working directory alone provides no process isolation. Tool results, including file contents and command output, are sent to OpenRouter when the model requests them.

## Run the calculator tests

These nine tests run locally without an API key.

```bash
uv run --locked python calculator/tests.py
```

The root-level `test_*.py` files are manual smoke scripts for the tool helpers. `test_write_file.py` overwrites tracked calculator fixtures, so run it in a disposable copy.
