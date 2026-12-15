## Skydive on Mac, a task for another PC

**Unofficial public preview. Installation is BLOCKED. No end-to-end test
with Skydive has been performed.** Plugin source integration is incomplete.
The legacy graphics adapter remains `UNAVAILABLE`.

[Skydive](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315)
takes voice or text and acts on the live Mac screen. Windows support is
coming soon. There is no public Skydive API. The proposed handoff uses
one already-connected UU Remote window on the Mac. Skydive would handle
the conversation and decide where to click. UU would carry the input to
the other machine and bring its screen back for verification.

| | Skydive on its own | Skydive + uu-computer-use (proposed) |
|---|---|---|
| Where Skydive runs | ChatGPT for macOS | Same Mac app |
| Target | Local Mac UI | A Windows PC or another physical machine visible inside UU Remote |
| Input | Voice or text directing local actions | One reviewed observation or approved click in the remote viewport |
| Evidence | Visible Mac screen | Remote state read back into a receipt keyed by task ID |
| Availability | macOS only | Offline task helper available, live path untested |

### Try the offline handoff

From the repository root, using Python 3.8+ with no extra packages

```sh
python3 skydive/bridge.py
python3 -m unittest
```

The demo prints a task, a blocked payment example and a simulated receipt.
It never opens a window, captures a screen, sends input or accesses credentials.

```python
from skydive.bridge import dispatch, receipt

task = dict(task_id="check-02", window="UU Remote • Lab-PC",
            target="Test counter", action="observe", expected_state="Count 1")
packet = dispatch(task)
print(packet)
```

Use the visible session label in place of the example. See
[`TASK_SCHEMA`](skydive/bridge.py) for limits. Keep all fields free of secrets.
A blocked receipt ends the task. Otherwise a human can review the packet
alongside the [operator prompt](skydive/SKILL.md). For a supervised trial,
confirm the exact device and approve each click separately. Agree on a local
stop control first. Esc is a stop instruction, with no listener in this script.

Record the actual readback with `receipt(task, status, screenshot_note,
observed_state, failure_reason)`. It adds `task_id` and `next_action`.
The helper checks supplied text. Only the operator can verify visual evidence.
Keyword checks can miss risks or flag harmless labels. Hand sensitive steps
back to a human.

### What has been tested

The [uu-computer-use maintainer](https://github.com/Kirakila7/uu-computer-use)
reported a screen → click → readback loop on a real Windows prototype.
One session showed 60 fps, 16 ms streaming latency and 0% packet loss.
Those figures describe that stream alone. Agent response time was unmeasured.

The wider UU Remote extension project is designed to reuse Codex or Claude
Code through official CLIs, existing signed-in sessions and subscription
allowances. This offline helper invokes neither CLI.
