# UU Computer Use for Codex

**UU AI Help You**<br>
Let Codex see and operate your remote PC through UU Remote

[简体中文](#中文) · [Try the offline preview](docs/SETUP.md) · [Engineering roadmap](docs/ENGINEERING.md) · [MIT](LICENSE)

> **Independent project · Public preview**<br>
> The Windows prototype completed a screen → click → readback loop in a maintainer test. This repository ships the offline test page, setup checks and design notes. **The plugin source and installer payload are pending.**<br>
> 非官方项目。当前可试离线点击页与环境预检，尚不能从本仓安装插件或控制远程电脑。

| Before · 点击前 | After one click · 单击后 |
| :---: | :---: |
| ![Offline target showing READY](docs/assets/ready.png) | ![Offline target showing CONFIRMED](docs/assets/confirmed.png) |

*Offline page captured locally · 本地离线页面截图，未连接远端*

## Why remote computer use?

A Windows app finishes a job on another PC. You can see the result in a UU Remote window, but explaining it to Codex means taking screenshots, describing where to click and sending another screenshot. What if Codex could check the result of one approved click itself?

| 1 · See | 2 · Click once | 3 · Read back |
| --- | --- | --- |
| Identify the intended window and its current state. | Agree on one visible target with the operator. | Check a fresh frame for the expected change. Stop if uncertain. |

This is the interaction we want to make repeatable. The public [offline target](docs/click-target.html) gives you a simple way to see why readback matters. Click twice and you are back where you started.

### Which tool fits?

| Task | Approach |
| --- | --- |
| You want to drive the remote desktop yourself | Use UU Remote directly. |
| A web app exposes a stable page element | A browser automation tool can target that element. |
| Your app offers a command or API with a reliable result | Use the direct interface and verify its return value. |
| A control is visible only inside a streamed desktop | UU Computer Use explores how Codex can act on that view and check the next frame under human supervision. |

### Windows field report

One session reported by the maintainer. No independent rerun of the Windows build was performed for this preview.

| Observation | Reported result |
| --- | --- |
| UU Remote stream | **60 fps** · **16 ms** stream latency · **0%** packet loss |
| Codex plugin | **0.1.1** · **6 tools** loaded · **8 tests** passed |
| Remote interaction | Screen observed → click sent → result read back |
| Graphics adapter | `UNAVAILABLE` · cause unresolved |

The stream figures describe that session only. End-to-end agent response time was not measured here. The successful interaction does not establish which capture path worked.

### Quick start

1. [Download the preview ZIP](https://github.com/Kirakila7/uu-computer-use/archive/refs/heads/main.zip) and extract it. Open `docs/click-target.html` locally in a browser.
2. Click the orange square **once**. Confirm that the label changes from `READY` to `CONFIRMED`. This works offline without a UU account and exercises only the page.
3. Optional, with Python 3.8+ installed, double-click `install.cmd` on Windows or run `python3 -I -B -S scripts/preflight.py --json` from the repository root on macOS/Linux. Expect `installation=BLOCKED` and exit code 2. [Interpret the checks](docs/SETUP.md).

### Roadmap

- [ ] Review and import the Windows source, reproduce the original tests, then verify installation and removal on a clean machine.
- [ ] Trace the graphics adapter's `UNAVAILABLE` result and retest capture and input separately.
- [ ] Test switching between two devices and reconnecting without replaying a click.
- [ ] Evaluate local Model Context Protocol (MCP) integrations for Claude Code and Antigravity. Both are proposals.

### Safety and FAQ

Use only devices you own or have explicit permission to operate. Keep a person present, close sensitive windows and stop on payment, login or permission prompts. Never share credentials, device codes, raw logs or desktop captures in issues. These are operator guidelines. Enforcement in the prototype has not been audited.

**Can I install 0.1.1 here?** No. That version identifies the tested Windows prototype. The launcher only runs local checks.

**Does this unlock paid UU features?** No. Use the regular UU client and your existing entitlements. This independent project does not include UU Remote or grant access to its services.

**How can I help?** If you would use this, star the repository or [tell us which visible state change you would verify](https://github.com/Kirakila7/uu-computer-use/issues). A short text example is enough.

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

## 中文

**UU AI Help You**<br>
让 Codex 透过 UU 远程看见并操作你的远程电脑。

### 为什么做这个插件

另一台 Windows 电脑上跑完了任务，结果只在软件窗口里。你能从 UU 串流看到它，想让 Codex 帮忙时，却得截图、解释按钮位置、自己点一下，再截一张图。我们想把最后一步也交给 Codex，让它在人的监督下看清目标、点击一次，再从新画面确认结果。

### 和其他工具有什么区别

| 你的任务 | 适合的方式 |
| --- | --- |
| 自己操作另一台电脑 | 直接使用 UU 远程。 |
| 网页中有可定位的按钮 | 用浏览器自动化按页面元素操作。 |
| 软件有命令行或 API | 直接调用接口，核对返回值。 |
| 按钮只出现在串流画面里 | 本项目探索由 Codex 识别画面、执行一次约定操作并回读。 |

### 真机数据

下表来自维护者提供的一次 Windows 原型记录。本次公开预览未独立复跑该构建。

| 项目 | 结果 |
| --- | --- |
| UU 串流 | **60 fps**，串流延迟 **16 ms**，丢包 **0%** |
| Codex 插件 | **0.1.1**，加载 **6 个工具**，**8 项测试通过** |
| 操作闭环 | 看到画面 → 点击 → 回读结果 |
| 图形适配器 | `UNAVAILABLE`，原因待查 |

16 ms 只描述当次串流，无法据此推算模型思考和整次操作耗时。已完成的点击也不能证明图形适配器恢复正常。

### 快速开始

1. [下载 ZIP](https://github.com/Kirakila7/uu-computer-use/archive/refs/heads/main.zip) 并解压，用浏览器打开本地的 `docs/click-target.html`。
2. 单击橙色方框，确认文字从 `READY` 变成 `CONFIRMED`。再点一次就会复位，这也解释了断线后为什么不能盲目补点。页面可离线体验，不连接远端。
3. 可选预检。已装 Python 3.8+ 的 Windows 用户可双击 `install.cmd`。macOS 或 Linux 用户在仓库根目录运行 `python3 -I -B -S scripts/preflight.py --json`。预览版预期显示 `BLOCKED` 并返回 2。[查看自检说明](docs/SETUP.md)。

### 路线图

- [ ] 审查并接入 Windows 源码，复跑原测试，在干净环境验收安装与卸载。
- [ ] 定位图形适配器 `UNAVAILABLE`，分开复测取帧和输入。
- [ ] 验证多设备切换与断线重连，防止误点另一台机器或重发旧操作。
- [ ] 评估通过本地 MCP 接入 Claude Code 和 Antigravity。两端均待验证。

### 安全与常见问题

只操作自有或明确获授权的设备，全程由人监督。关闭敏感窗口，出现登录、付款或授权提示时停下，由本人处理。公开反馈请用文字描述，不要附凭据、设备码、原始日志或桌面截图。这些是使用建议，原型的强制保护能力尚待审查。

**现在能装 0.1.1 吗？** 不能。这个版本号来自 Windows 原型。本仓只提供预检入口，暂未包含插件源码和安装负载。

**能免掉 UU 的收费吗？** 不能。请通过正常客户端使用已有权益。项目独立开发，不代表 UU 或 OpenAI，MIT 许可仅适用于本仓内容。

**如何参与？** 欢迎 Star 关注进度，或在 [Issues](https://github.com/Kirakila7/uu-computer-use/issues) 留下一句话，说明你希望 Codex 点击什么、看到哪种变化才算成功。

### Docs · 文档

[安装与自检](docs/SETUP.md) · [优化与验收方案](docs/ENGINEERING.md) · [演示脚本](docs/DEMO.md) · [传播计划与文案草稿](docs/GTM.md) · [llms.txt](llms.txt)

**Keywords / 关键词**<br>
Codex computer use · UU Remote · GameViewer · remote desktop AI agent · human-in-the-loop · MCP roadmap · UU 远程 · Windows 远程桌面 · AI 操作电脑 · 点击回读
