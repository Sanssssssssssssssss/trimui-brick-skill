<h1 align="center">
  <img src="./docs/wordmark.svg" width="366" alt=""><br>
  <sub>TRIMUI Brick 配置 Skill</sub>
</h1>

<p align="center">
  <strong>简体中文</strong> &nbsp;·&nbsp; <a href="./README.en.md">English</a>
</p>

<p align="center">
  <img src="./docs/pit-stop.webp" width="100%" alt="微缩车队为紫色掌机做赛前准备，叉车把存储卡送进保护箱，技师在屏幕旁比对色卡。">
</p>

<p align="center">
  <strong>给 GB 加个复古外框，GBA 还用原来的比例。</strong><br>
  让 Codex 先备份指定存档和配置，再调整 Brick 或 Brick Pro。
</p>

<p align="center">
  <strong><a href="#安装">安装</a></strong> &nbsp;·&nbsp; <a href="#第一次接卡">第一次接卡</a> &nbsp;·&nbsp; <a href="./skills/trimui-brick-setup/references/saves-and-rollback.md">备份与恢复</a> &nbsp;·&nbsp; <a href="./skills/trimui-brick-setup/references/sources-and-validation.md">实测记录</a>
</p>

告诉 Codex 要调哪个机种、保留哪些设置。它会顺着卡上的启动脚本，找到实际使用的模拟器、核心和配置文件。

## 安装

复制完整的 [`trimui-brick-setup` 文件夹](skills/trimui-brick-setup) 到 `~/.codex/skills/`。Windows 上通常是 `%USERPROFILE%\.codex\skills\`。已有同名版本时，先比较并备份旧版。确认下面的文件存在，然后开启新的 Codex 会话。

```text
~/.codex/skills/trimui-brick-setup/SKILL.md
```

## 第一次接卡

先在掌机上保存并退出游戏。等写入结束，再打开 USB 存储模式，或关机取卡接读卡器。遇到格式化或修复提示时先取消。

**先让它认卡**，确认设备、系统和存档位置。下面的游戏名可换成你自己的。

> 使用 `$trimui-brick-setup` 只读检查刚接入的 Brick Pro。找出《灯塔》实际使用的核心、普通存档和所有即时存档，列出备份清单，等我确认。

**再给出具体任务**，比如只调整一组画面设置。

> 使用 `$trimui-brick-setup` 把《灯塔》的存档和要改的配置备份到电脑。校验通过后，只给 GB 和 GBC 加复古外框。保留 GBA 当前比例和游戏分类。最后告诉我备份在哪、怎样撤销。

每次接卡都要重新确认盘符和设备。Brick 是 TG3040，Brick Pro 是 TG4040，部分系统会共用 `tg5040` 目录，仅凭目录名无法认定机型。

## 哪些改动可以撤销

写入前，Codex 把所选存档和待改配置复制到电脑上的新目录，核对 SHA-256，再检查源文件有没有变化。卡断开或文件变化时会停下来。写入后按清单复核，记录新增和替换的文件。

撤销外框时只恢复相关配置，保留后来玩出的进度。**选定文件的备份只能保护清单里的内容。** 更换固件需要单独准备适配机型的恢复方案。

| 想做的事 | 从哪里看起 |
| --- | --- |
| 找到存档、即时存档与关联文件 | [备份清单和恢复步骤](skills/trimui-brick-setup/references/saves-and-rollback.md) |
| 给某一版游戏匹配金手指 | [ROM 版本、哈希和启用方式](skills/trimui-brick-setup/references/cheats.md) |
| 改主题、滤镜、外框和缩放 | [显示配置](skills/trimui-brick-setup/references/visuals.md) |
| 设置 NDS 主副屏或检查移植游戏 | [DraStic 布局和 PortMaster](skills/trimui-brick-setup/references/ds-and-ports.md) |

## 实机验证到哪一步

Brick Pro TG4040 上已完成指定存档备份、配置写入和受保护文件校验。用户反馈一款 GBA 游戏已显示满血。原版 Brick 仍待实机验证。外框效果、滤镜帧率和 NDS 按键布局也需要在相应版本上确认。[查看来源和实测范围](skills/trimui-brick-setup/references/sources-and-validation.md)

安全弹出后，重开游戏，先确认旧进度能读，再检查画面、按键和流畅度。

## 单独使用备份工具

Python 3.11 及以上版本即可运行，依赖均来自标准库。在 `skills/trimui-brick-setup/` 下准备 [`selected-files.json`](skills/trimui-brick-setup/references/saves-and-rollback.md#helper-commands)，只填核对过的卡内相对路径。把示例的 `X:/` 换成本次确认的盘符，目标选电脑上尚不存在的目录。

```powershell
python scripts/card_snapshot.py backup --root X:/ --files-from selected-files.json --dest C:/handheld-backups/run-001
python scripts/card_snapshot.py verify --root C:/handheld-backups/run-001/files --manifest C:/handheld-backups/run-001/manifest.json
```

[`card_snapshot.py`](skills/trimui-brick-setup/scripts/card_snapshot.py) 按清单备份和校验，[`rom_identity.py`](skills/trimui-brick-setup/scripts/rom_identity.py) 读取 ROM 或 ZIP 内指定成员的标识。两个脚本都只读源卡。

在仓库根目录运行 `python -X utf8 -m unittest discover -s tests -v`。测试使用临时文件，无需掌机。原创文档和代码采用 [MIT 许可](LICENSE)。第三方资源遵循各自许可，游戏、BIOS 和个人存档由使用者自行准备。
