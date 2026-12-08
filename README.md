# Coding Interview Academy

A complete Java + Python coding interview manual for experienced engineers.
It contains 100 topics split into two top-level domains:

- **Java**: 50 topics
- **Python**: 50 topics

Each topic includes:

- the interview question;
- a verbal model answer;
- the reasoning/approach;
- copyable Java/Python code;
- time and space complexity;
- tricky edge cases;
- follow-up questions.

## Start the terminal manual

Git Bash or Ubuntu:

```bash
cd /c/Agents/codingInterviewQ   # Git Bash
# or: cd /mnt/c/Agents/codingInterviewQ  # Ubuntu/WSL
./run.sh
./runManually.py
```

If a copied filesystem lost executable permission, use `bash run.sh`,
`python3 runManually.py`, or `bash runManuallyUi.sh`. These avoid
`Permission denied`/OS error 13.

PowerShell:

```powershell
cd C:\Agents\codingInterviewQ
python .\runManually.py
```

Menu:

1. choose Java or Python;
2. choose a topic group;
3. choose a question;
4. press:
   - `c` to copy code;
   - `w` for the safe line-by-line walkthrough;
   - `b` to go back;
   - `0` to exit.

Choose **Latest Updates** from the main menu for official source checks.

## Start the browser UI

```bash
./runManuallyUi.sh
```

Or:

```bash
python runManuallyUi.py
```

If a copied archive lost executable permission, use
`bash runManuallyUi.sh`.

The UI opens your configured browser by default. Use `--no-browser` for a
server-only or remote/Ubuntu session:

```bash
./runManuallyUi.sh --no-browser
```

Open the printed localhost URL in Firefox/Mozilla or another browser.

The **Latest Updates** button opens a modal showing the checked-at time,
what the reachable official page reported, why it matters, and what to learn
next. Results are labeled `online`, `cached`, or `local`; failed network/TLS
checks use the last successful page metadata or local source references and
never invent a release or feature.

The bounded official source list is OpenJDK, Oracle Java documentation, Python
What's New, Spring Boot, and FastAPI. Successful metadata is cached in the
current user's local cache directory; the academy itself remains
dependency-free.

## Direct commands

```bash
./run.sh --list
./run.sh --domain Java
./run.sh --domain Python
./run.sh --topic java-two-sum
./run.sh --topic python-longest-unique-substring
./run.sh --topic java-two-sum --copy
./run.sh --topic python-min-window --walkthrough
./run.sh --latest
```

## Java path

The Java menu includes:

- Arrays and hashing
- Strings
- Two pointers and sliding window
- Stack and monotonic stack
- Linked lists
- Trees, heaps, and graphs
- Binary search and sorting
- Dynamic programming and backtracking
- Java language and collections
- JVM, memory, and concurrency
- Spring and Spring Boot
- Hibernate and persistence

Senior Java topics include String/JVM behavior, equals/hashCode, HashMap,
generics, streams, exceptions, GC/JFR reasoning, JMM, volatile, locks,
deadlocks, CompletableFuture, dependency injection, transactions/proxies,
REST contracts, security, Hibernate N+1, entity state, dirty checking,
optimistic/pessimistic locking, and follow-up tradeoffs.

## Python path

The Python menu includes:

- the same core DSA patterns in Python;
- Python language/runtime behavior;
- generators, decorators, descriptors, data model, typing;
- asyncio cancellation, TaskGroup, timeouts;
- FastAPI dependencies, validation, lifespan, ASGI deployment;
- Django ORM and prefetch/select_related;
- SQLAlchemy Session/AsyncSession loading;
- pytest fixtures and external-boundary testing;
- Pydantic;
- Celery/RQ retry/idempotency;
- caching;
- packaging and reproducibility.

## How to study one topic

For every topic, speak in this order:

1. Restate the problem and clarify inputs/output.
2. State constraints and edge cases.
3. Give the invariant or data structure.
4. Explain time and space complexity.
5. Walk through one normal and one tricky example.
6. Code the simplest correct solution.
7. Discuss alternatives and tradeoffs.
8. Answer the listed follow-up without immediately coding.

## How to practice sliding window

Use one invariant:

- expand right;
- update the window statistic;
- shrink from left while invalid;
- update the best answer only when valid;
- prove every element enters and leaves at most once.

The main variants are:

- fixed-size window;
- maximum/minimum valid window with an `at most` rule;
- exact count via `atMost(k) - atMost(k-1)`;
- window containing all target counts;
- event-time/streaming bounded state.

## Interview setup prompts

```text
Use the Java track. Ask me one question from Arrays and Hashing without
showing the answer. After I respond, score correctness, complexity, edge
cases, and communication, then reveal the model answer.
```

```text
Use Python. Give me a Sliding Window question at senior level with input
constraints and two examples. I will solve it verbally first.
```

```text
Ask a Spring Boot + Hibernate system-design/coding interview question.
Focus on transactions, N+1, concurrency, and failure recovery. Do not reveal
the answer until I provide my design.
```

## Requirements

- Python 3.10+ runs both launchers.
- No third-party Python dependency is required.
- Java snippets are display/copy material and run in the Java/JVM version you
  choose for your environment.
- Framework snippets use placeholders such as `Order`, `service`, and
  repositories; copy them into an existing application only after adapting
  package names and versions.
- The manual and UI never execute copied code.

## Test

```bash
python -m unittest discover -s tests -v
```

No course can guarantee passing an interview, but this academy is designed to
cover the recurring language, DSA, framework, concurrency, database, and
communication areas tested at senior Java/Python levels.
