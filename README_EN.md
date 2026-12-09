<p align="center">
  <img src="Images/Logo.png" alt="BlueOS Logo" width="360" />
</p>

<h1 align="center">BlueOS 1.0 for OnePlus 8T (kebab)</h1>

<p align="center">
  <a href="README.md">简体中文</a> | English
</p>

<p align="center">
  <img src="Images/Head.jpg" alt="BlueOS for OnePlus 8T" width="100%" />
</p>

This repository hosts the OnePlus 8T (`KB2005` / `kebab`) port and OTA metadata for BlueOS 1.0, based on [BlueOS by m89wppy](https://github.com/m89wppy/BlueOS) (LineageOS 24.0 / Android 17).

For more supported devices, see: <https://m89wppy.github.io/BlueOS/>

## What's Included

- BlueOS 1.0 on Android 17 / LineageOS 24.0 with EROFS dynamic partitions and MindTheGapps pre-installed.
- Full Simplified Chinese (`values-zh-rCN`) translations for BlueOS settings, Wallpaper & style, Launcher widgets, voice conversation assistant, Updater, lock screen, and Setup Wizard.
- Dynamic Island positioning adjusted for the OnePlus 8T's top-left punch-hole camera, centered in the status bar at the same vertical height as the cutout.
- Dolby Atmos, device-side Torch Light Control, OnePlus Warp Charge 65W (including "Warp charging" lockscreen indicator), and RichTap AW8697 X-axis linear motor haptics.
- Fixed post-boot 120Hz refresh rate behavior and added a "Clear all" button in Recents.
- Pre-installs **BSG GCam 9.2 (`snapcam`)** with system-level auxiliary multi-camera unlock and the OnePlus 8T config (`/product/etc/gcam/MGC-9.2-OP8T.xml`, also attached to Releases), alongside LineageOS Aperture.
- Built-in System Updater configured to check `updates/kebab.json` and download releases directly from this repository's GitHub Releases.

## Camera Note (Why Stock OOS Camera Is Not Included)

- The legacy OOS 11 `OnePlusCamera` (targetSdk 29) hits low-level `CamX` / ABI crashes against OOS 14 vendor camera blobs (`camera.qcom.so`) and the Android 17 runtime when capturing photos, switching to video, or changing aspect ratios. Newer OOS 14 `OplusCamera` builds rely on SM8450/8550-specific `oplus_camera_feature_config` files that do not exist on OnePlus 8T.
- To make full use of the OnePlus 8T's camera hardware reliably, this ROM ships **BSG GCam 9.2** with all auxiliary lenses unlocked. Import `MGC-9.2-OP8T.xml` in `More settings -> Configs -> Load` after first launch for best results.

## Screenshots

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

## Installation

### Clean Flash from Another ROM (Wipes Data)

1. Unlock the bootloader and back up your data.
2. Download `recovery.img` and `BlueOS-1.0-kebab-*.zip` from [Releases](https://github.com/Japerz12138/BlueOS-8T/releases).
3. Flash BlueOS Recovery in fastboot mode and reboot into recovery:
   ```bash
   fastboot flash recovery recovery.img
   fastboot reboot recovery
   ```
4. In Recovery, select `Factory reset` -> `Format data/factory reset`.
5. Go back to the main menu, select `Apply update` -> `Apply from ADB`, and run on your PC:
   ```bash
   adb -d sideload BlueOS-1.0-kebab-*.zip
   ```
6. Select `Reboot system now` once finished.

### Updating an Existing Build (No Data Wipe)

- OTA: Open `Settings -> System -> System updates` on the phone to check for and install updates directly from GitHub Releases.
- Local sideload: Reboot into Recovery, select `Apply update` -> `Apply from ADB`, and `adb -d sideload` the newer ZIP without formatting data.

## Contributing

Issues and Pull Requests are welcome:

- `translations/`: Simplified Chinese (`values-zh-rCN`) string resources for BlueOS; edit the XML files directly and open a PR.
- `patches/`: Source diffs and added device files for OnePlus 8T (Dynamic Island, Torch Light Control, Dolby Atmos, camera, and OTA updater).
- `local_manifests/`: Repo manifests for syncing the device trees and dependencies on top of LineageOS 24.0.
- `updates/`: OTA metadata (`kebab.json`) consumed by the built-in Updater.

To build from source, follow [BlueOS BUILDING.md](https://github.com/m89wppy/BlueOS/blob/main/BUILDING.md) to sync LineageOS 24.0, place `local_manifests/` under `.repo/local_manifests/`, apply upstream BlueOS patches followed by `patches/` and `translations/`, and sign the build with your own keys.

## License & Credits

This project is based on [BlueOS by m89wppy](https://github.com/m89wppy/BlueOS), distributed under the Apache License 2.0 with its attribution requirement. See [LICENSE](LICENSE), [NOTICE](NOTICE), and [NOTICE.md](NOTICE.md) for full terms and third-party notices.

- [BlueOS by m89wppy](https://github.com/m89wppy/BlueOS): Upstream BlueOS project
- [LineageOS](https://lineageos.org/): Android 17 / LineageOS 24.0 base and `kebab` device trees
- Antigravity: Porting, localization, and debugging assistance
