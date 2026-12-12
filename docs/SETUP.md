# Offline preview · 安装入口与状态自检

[README](../README.md) · [Engineering plan](ENGINEERING.md) · [Click target](click-target.html)

This checkout includes a Windows launcher and a read-only Python check. It ships no Codex plugin. Download and extract the [source ZIP](https://github.com/Kirakila7/uu-computer-use/archive/refs/heads/main.zip) or clone the repository. Review the scripts before running them. Use a trusted Python 3.8+ installation.

## 本地能做什么

1. 解压到独立目录。Windows 已配置 Python 3.8+ 时，双击根目录的 `install.cmd`。它会尝试 `py.exe -3`，找不到启动器时尝试 `python.exe`。若系统提示安装 Python，可直接取消。命令行使用 `install.cmd --no-pause` 可跳过末尾暂停。
2. 其他平台或需要机器可读结果时，在仓库根目录执行下方命令。Windows 可把 `python3` 换成 `py -3`。
3. 单独在浏览器打开解压后的 `docs/click-target.html`。初始显示 READY，单击橙色方框后应显示 CONFIRMED 和对勾。第二次点击会复位。这个动作只验证本地页面。GitHub 文件预览显示 HTML 源码。

```sh
python3 -I -B -S scripts/preflight.py --json
```

| Field | Meaning / 判读 |
| --- | --- |
| `host`, `windows_host`, `python` | Interpreter platform and version. 只反映当前运行环境。 |
| `preview_files`, `missing` | Checks presence of the launcher, target, this guide and license. 仅查存在性，不验证文件完整性。 |
| `plugin_payload=NOT_SHIPPED`, `installation=BLOCKED` | Fixed for this edition. 本版始终停止安装，手工放入文件也不会激活插件。 |
| `uu_session`, `graphics_adapter`, `codex_tools` | Always `NOT_CHECKED`. 自检没有连接 UU、枚举工具或探测显卡。Windows 原型报告的 `UNAVAILABLE` 是另一条记录。 |

**Expected exit code is 2** for an intact preview with installation blocked. A missing required file returns 1. The launcher may also return a Python startup error. Verify the JSON fields before interpreting a numeric code. There is no successful install path in this revision.

退出码 2 配合完整 JSON 表示预检结束且安装受阻。缺文件时脚本返回 1。若启动器报错或无 JSON，先检查 Python 和解压目录。无需管理员权限、UU 登录信息或任何密钥。删除解压目录即可移除这份预览。

## Planned installer · 后续安装流程

- 将已审查的 Windows 源码与一份版本清单一起提交。清单注明文件、散列、兼容范围和工具名称。先在干净用户环境中复现，再开放安装分支。
- 预检通过后展示将修改的用户级路径、版本和权限请求，获得确认再写入。遇到未知版本、路径冲突、原有配置或校验失败就停止。保留用户已有内容，支持回滚和卸载。
- 安装后分开报告插件发现、工具加载、图形探测、画面新鲜度和人工授权状态。默认只读。由用户选择一台已授权的测试机，在离线页面执行一次确认过的点击并回读，随后断开。任何一步失败都不自动补点。
- 发布前在 Windows 验证路径含空格及中文、缺 Python、缺负载、重复安装、取消和回滚。以下测试只覆盖当前 Python 预检。

```sh
python3 -B -m unittest discover -s tests -v
```
