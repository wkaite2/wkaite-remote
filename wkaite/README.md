# wkaite todesk 客户端构建

## 直接下载

固定下载页：**http://220.154.11.66:21120/**

所有安装包均从固定下载页直接下载，不需要经过 GitHub。提供 Windows（x64/ARM64）、Ubuntu/Debian（x64/arm64）、macOS（Intel/Apple Silicon）和 Android（多种架构）安装包。Ubuntu 推荐使用 `wkaite-todesk-1.5.1.4-ubuntu-x86_64-offline.deb`，已内置键鼠控制所需的 `libxdo.so.3`。

基于 RustDesk `1.5.1` 固定提交 `23e5bb471a040d62f0a6ad52591fb30784265b73` 生成 wkaite todesk 跨平台安装包。

## 产物

- Windows 10/11：x86_64 MSI 和便携 EXE
- Ubuntu/Debian：x86_64/arm64 DEB、x86_64 AppImage
- macOS：Intel/Apple Silicon DMG
- Android：arm64/x86_64 APK，并提供通用 APK
- `SHA256SUMS` 和下载页面

客户端构建时锁定以下配置：

```text
产品名称: wkaite todesk
应用包名: com.wkaite.remote
ID/中继服务器: 220.154.11.66
服务器公钥: Bs0Kogt1I6aQfDvZFyqu3ZF7ZdRDW0evNRGO0DPX3hQ=
```

自动更新检查、RustDesk 公共 API 设备注册和服务器设置修改均被关闭，避免客户端更新后脱离自建服务器。

## 本地测试

```bash
python3 -m unittest discover -s wkaite/tests -v
```

实际跨平台安装包由 [GitHub Actions](.github/workflows/wkaite-client-release.yml) 构建。只构建 Windows x64 MSI/EXE 时，使用 [Windows release](.github/workflows/wkaite-windows-release.yml)；它固定在 `windows-2022` runner 上，不需要在 Ubuntu 本机安装 MSVC、Windows SDK 或 WiX。

## 发布流程

1. 将 `client-builder/release-repo` 推送为 GitHub 仓库。
2. 按 [SIGNING.md](SIGNING.md) 写入 Android 签名 Secrets。
3. 只发布 Windows 时，运行 `wkaite todesk Windows release` 工作流并填写目标标签；该入口只构建 `windows-2022` x64，产出 MSI、便携 EXE 和 `SHA256SUMS`。
4. 需要全部平台时，运行 `wkaite todesk release` 工作流，填写例如 `wkaite-v1.5.1.4` 的标签。
5. 工作流生成安装包、校验哈希，并发布 GitHub Release。
6. 将完整资产上传到固定下载服务器，并同步生成 `SHA256SUMS`。

Windows 安装后桌面/开始菜单快捷方式应显示 `wkaite todesk`。升级安装会清理旧 `RustDesk` 快捷方式；若仍看到旧名称，说明安装的是旧 MSI，而不是当前工作流产出的包。

完整的 Windows Authenticode 与 macOS Developer ID/公证需要额外证书。没有证书时，安装包可生成并安装，但 Windows SmartScreen 和 macOS Gatekeeper 可能显示未验证来源提示。

## 安全

Android 上传密钥位于 `client-builder/secrets/`，已从 Git 排除且权限为 `600`。该密钥必须长期保留；丢失后，已安装 Android 客户端无法无卸载升级。其余凭据只放在 GitHub Actions Secrets。
