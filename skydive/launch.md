# X launch copy

## Short post

I want to tell Skydive on my Mac “check the counter on my Windows box” and get a receipt back.

uu-computer-use proposes one approved click through UU Remote, then a visual check.

Unofficial preview. Install blocked. Untested with Skydive.

github.com/Kirakila7/uu-computer-use

## Long post

I keep coming back to the last five seconds of a remote task. Did the click land? Did the counter change? Do I have to switch back to the other machine to check?

Here’s the Skydive workflow I want on my Mac.

“Click the blue test button on Lab-PC once. Tell me what changed.”

Skydive would find the UU Remote window and ask me to confirm the target. UU would carry the click to the Windows PC. Then I’d get a receipt with the actual counter value. If the stream freezes, I want a failure report and zero retries.

The uu-computer-use maintainer has verified screen → click → readback on a Windows prototype. The Skydive handoff is still a proposal. There’s no public API.

The offline Python demo shows the task format, the safety block and a simulated receipt. Unofficial preview, installation blocked, no live Skydive test yet.

https://github.com/Kirakila7/uu-computer-use

## Thread opener

1/ Skydive runs on my Mac. The job I want checked is on a Windows PC.

What if Skydive handled the conversation and UU Remote carried one approved click? Here’s how I’d verify the result, even on a flaky stream.

Unofficial preview. Install blocked. Untested with Skydive.

## 30-second storyboard

Record the terminal locally before editing. **实拍** means genuine footage
of the offline Python demo only. **示意** means a drawn diagram or title card.
Keep “CONCEPT • NO LIVE SKYDIVE TEST” on diagrams and “OFFLINE SIMULATION”
on terminal shots. Use a human narrator. Never composite a successful remote
click or imitate a live Skydive reply. A dash marks a beat of silence.

| Second | Picture | Voiceover | Caption |
|---|---|---|---|
| 00–01 | 示意 · Mac outline | My Mac's here. | Mac |
| 01–02 | 示意 · Separate PC | My Windows box | Windows PC |
| 02–03 | 示意 · Widen gap | is over there. | Two machines |
| 03–04 | 示意 · Speech bubble | Can Skydive | Proposed workflow |
| 04–05 | 示意 · Counter sketch | check that counter | Check the counter |
| 05–06 | 示意 · Question mark | for me? | No live test |
| 06–07 | 示意 · Mac label | Skydive would listen. | Voice or text |
| 07–08 | 示意 · UU frame | UU would carry | UU Remote |
| 08–09 | 示意 · Dotted arrow | the click. | Proposed input path |
| 09–10 | 实拍 · Terminal prompt | Here's the offline demo. | Python 3 |
| 10–11 | 实拍 · Show command | — | python3 skydive/bridge.py |
| 11–12 | 实拍 · Run command | One task. | Simulated dispatch |
| 12–13 | 实拍 · Scroll to task_id | One ID. | demo-01 |
| 13–14 | 实拍 · Highlight window | Check the machine. | Lab-PC |
| 14–15 | 实拍 · Highlight target | Find the button. | Blue test button |
| 15–16 | 实拍 · Approval instruction | Ask me first. | Approval required |
| 16–17 | 示意 · Pause icon | No approval? | Wait |
| 17–18 | 示意 · Stop card | No click. | Stop |
| 18–19 | 实拍 · Show blocked_example | A payment request | Payment example |
| 19–20 | 实拍 · Highlight blocked | gets blocked. | Human takeover |
| 20–21 | 实拍 · Scroll to receipt | Here's a separate | Sample only |
| 21–22 | 实拍 · Highlight SIMULATED ONLY | simulated receipt. | Simulated receipt |
| 22–23 | 实拍 · Highlight observed_state | Count one | Fictional value |
| 23–24 | 实拍 · Hold simulation note | is sample data. | No PC controlled |
| 24–25 | 示意 · Frozen frame icon | Frozen stream? | Failure case |
| 25–26 | 示意 · Empty readback | Stop and report. | No verified result |
| 26–27 | 示意 · Cross out retry | Never click twice. | No retry |
| 27–28 | 示意 · Project name | uu-computer-use. | Unofficial preview |
| 28–29 | 示意 · Status card | Install blocked. | Installation BLOCKED |
| 29–30 | 示意 · Hold card | Skydive untested. | No live Skydive test |
