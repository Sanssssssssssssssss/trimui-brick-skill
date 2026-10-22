# TRIMUI Brick 配置 Skill

给 Codex 使用的 **Brick / Brick Pro 配置助手**：识别设备与系统，保护指定游戏存档，再处理金手指、主题、复古外框、明亮滤镜和 NDS 双屏布局。

重点是让已有的卡更好用，并留下可核对的备份和恢复步骤。

## 使用

将仓库中的 [`skills/trimui-brick-setup`](skills/trimui-brick-setup) 文件夹复制到 `~/.codex/skills/`。Windows 通常是 `%USERPROFILE%\.codex\skills\`。已有同名 skill 时先比较内容并保留旧版本。重新启动 Codex 会话后，可以说：

> 使用 $trimui-brick-setup 检查我的 Brick Pro。只备份我指定的游戏存档，保留分类，给准确匹配的游戏配金手指；GBA 保持当前大小，GB/GBC 加复古外框。

也支持先研究方案：

> 使用 $trimui-brick-setup 看看我的 NDS 怎么设置大主屏、小副屏。先读配置并解释方案。

Skill 会依据本次授权决定是否修改设备。插入 SD 卡后会重新核对盘符、设备和系统布局。

## 包含内容

| 内容 | 作用 |
| --- | --- |
| `SKILL.md` | 设备识别、操作顺序、授权范围、验证与交接 |
| `references/` | 存档、金手指匹配、显示、DS / PortMaster 及来源 |
| `scripts/card_snapshot.py` | 按明确文件清单备份到电脑，校验备份或原文件 |
| `scripts/rom_identity.py` | 读取 ROM / ZIP 内 ROM 的哈希与部分平台头信息 |

辅助脚本只需 Python 3.11+，使用标准库。它们不会向源 SD 卡写入。配置写入由 Agent 按实际设备和用户要求生成，避免把某张卡的盘符、路径和个人偏好写死。

## 验证边界

流程来自一次 Brick Pro TG4040 的实际配置：保存了指定游戏存档，校验了配置写入和受保护文件，并收到一款 GBA 游戏显示满血的用户反馈。**这不等于所有游戏金手指均经过实测。**

- Brick 原版：纳入识别与适配流程，尚无本项目的实机验证。
- 复古显示：配置与文件路径已验证；掌机显示和帧率检查由用户稍后进行。
- NDS：检查了已装 DraStic 配置并研究布局；具体按键与布局仍需按版本验证。
- 备份工具：通过临时目录中的真实文件复制、损坏检测、路径越界和 ZIP 选择测试。

详见 [来源与实测范围](skills/trimui-brick-setup/references/sources-and-validation.md)。固件替换需要另行制定型号对应的恢复方案；本项目没有刷机验证。

## 开发检查

```sh
python -X utf8 -m unittest discover -s tests -v
```

测试只使用生成的假存档与 ROM 头，不需要掌机或商业游戏。GitHub Actions 在 Windows 和 Linux 上运行同一组测试。

## 许可

原创文档与辅助代码使用 [MIT License](LICENSE)。第三方主题、遮罩、模拟器与数据库按各自上游许可使用；本仓库提供来源和适配方法。仓库不包含个人存档、设备序列号、ROM、BIOS 或商业游戏资源。
