<p align="center">
  <img src="Images/Logo.png" alt="BlueOS Logo" width="360" />
</p>

<h1 align="center">BlueOS 1.0 for OnePlus 8T (kebab)</h1>

<p align="center">
  简体中文 | <a href="README_EN.md">English</a>
</p>

<p align="center">
  <img src="Images/Head.jpg" alt="BlueOS for OnePlus 8T" width="100%" />
</p>

这是一加 8T（`KB2005` / `kebab`）的 BlueOS 1.0 适配与 OTA 发布仓库，基于 [BlueOS by m89wppy](https://github.com/m89wppy/BlueOS)（LineageOS 24.0 / Android 17）。

如果想要查看更多支持机型，请查看：<https://m89wppy.github.io/BlueOS/>

## 适配内容

- 系统基于 BlueOS 1.0（Android 17 / LineageOS 24.0），使用 EROFS 动态分区，内置 MindTheGapps。
- 补全了 BlueOS 相关界面和设置的简体中文翻译（`values-zh-rCN`），包括设置项、壁纸与样式、桌面小组件、角色对话助手、系统更新、锁屏与开机向导。
- 针对一加 8T 左上角挖孔调整了灵动岛位置，使其居中对齐在状态栏顶部，与前置摄像头处于同一高度。
- 集成了杜比全景声（Dolby Atmos）、设备侧手电筒多级亮度调节以及一加 65W 超级闪充（Warp Charge 65W）。
- 预装一加相机（OnePlusCamera）并保留 LineageOS 原生 Aperture 相机。
- 系统更新器已指向本仓库的 `updates/kebab.json` 与 GitHub Releases，后续版本可以直接在手机上检查并下载更新。

## 现阶段问题

- 开机时会有一段时间的掉帧以及屏幕延迟问题，放置一会即可。
- OOS 相机还有点问题，建议暂时自行安装第三方相机。

## 界面截图

<table>
  <tr>
    <td><img src="Images/Screenshot_1.png" alt="Screenshot 1" width="220" /></td>
    <td><img src="Images/Screenshot_2.png" alt="Screenshot 2" width="220" /></td>
    <td><img src="Images/Screenshot_3.png" alt="Screenshot 3" width="220" /></td>
    <td><img src="Images/Screenshot_4.png" alt="Screenshot 4" width="220" /></td>
  </tr>
  <tr>
    <td><img src="Images/Screenshot_5.png" alt="Screenshot 5" width="220" /></td>
    <td><img src="Images/Screenshot_6.png" alt="Screenshot 6" width="220" /></td>
    <td><img src="Images/Screenshot_7.png" alt="Screenshot 7" width="220" /></td>
    <td></td>
  </tr>
</table>

## 刷入方式

### 从其他系统首次刷入（需要清除数据）

1. 解锁 Bootloader，并备份手机里的重要数据。
2. 前往 [Releases](https://github.com/Japerz12138/BlueOS-8T/releases) 下载对应版本的 `recovery.img` 和 `BlueOS-1.0-kebab-*.zip`。
3. 在 Fastboot 模式下刷入 BlueOS Recovery 并重启到 Recovery：
   ```bash
   fastboot flash recovery recovery.img
   fastboot reboot recovery
   ```
4. 在 Recovery 中选择 `Factory reset` -> `Format data/factory reset`。
5. 返回主菜单，选择 `Apply update` -> `Apply from ADB`，在电脑上执行：
   ```bash
   adb -d sideload BlueOS-1.0-kebab-*.zip
   ```
6. 刷入完成后选择 `Reboot system now`。

### 已有版本升级（无需清除数据）

- 在线更新：打开手机“设置 -> 系统 -> 系统更新”，直接检查并安装来自本仓库 Releases 的更新包。
- 本地覆盖：进入 Recovery，选择 `Apply update` -> `Apply from ADB`，直接 `adb -d sideload` 新版刷机包即可。

## 参与贡献

欢迎通过 Issue 反馈问题，或直接提交 Pull Request 协助修复与完善：

- `translations/`：BlueOS 简体中文翻译文件（`values-zh-rCN`），可以直接修改对应 XML 并提交 PR。
- `patches/`：本仓库针对一加 8T、灵动岛、手电筒亮度、杜比音效、相机及更新器所做的源码补丁与附加配置文件。
- `local_manifests/`：基于 LineageOS 24.0 同步完整编译环境所需的 manifest 文件。
- `updates/`：供系统更新器读取的 OTA 索引文件（`kebab.json`）。

如需自行复现编译，请先参考 [BlueOS BUILDING.md](https://github.com/m89wppy/BlueOS/blob/main/BUILDING.md) 同步 LineageOS 24.0 源码，放入 `local_manifests/` 后同步设备树与依赖，再依次应用 BlueOS 上游补丁、本仓库 `patches/` 补丁及 `translations/` 翻译文件，并使用自己的签名密钥编译。

## 开源许可与致谢

本项目基于 [BlueOS by m89wppy](https://github.com/m89wppy/BlueOS)，沿用其 Apache License 2.0 许可及署名要求，完整条款与第三方声明见仓库中的 [LICENSE](LICENSE)、[NOTICE](NOTICE) 和 [NOTICE.md](NOTICE.md)。

- [BlueOS by m89wppy](https://github.com/m89wppy/BlueOS)：BlueOS 上游项目与核心改动
- [LineageOS](https://lineageos.org/)：Android 17 / LineageOS 24.0 基础系统及 `kebab` 设备树
- Antigravity：适配、汉化与调试协助
