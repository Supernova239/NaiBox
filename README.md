# NaiBox · 东南大学校园网工具箱

在 Windows 上连接 SEU-WLAN、查看网络质量、查询校园网账单和设备。可按需开启后台监测、自动重连和自动认证。本项目由个人开发，与学校官方服务相互独立。

**[下载 Windows x64 免安装版](https://github.com/klay7w/NaiBox/releases/latest/download/NaiBox-windows-x64.zip)** · [SHA-256 校验文件](https://github.com/klay7w/NaiBox/releases/latest/download/NaiBox-windows-x64.zip.sha256) · [所有版本](https://github.com/klay7w/NaiBox/releases)

## 下载与首次使用

**Windows 10/11 x64** · 免安装 · 无需 Python · 自动认证和账户查询需要 Microsoft Edge 桌面版。

1. 点击上方下载链接获取 `NaiBox-windows-x64.zip`，也可以在[最新版本](https://github.com/klay7w/NaiBox/releases/latest)的 **Assets** 中选择同名文件。
2. 右键 ZIP 选择「全部解压」，把整个 `NaiBox` 文件夹放在固定位置。保留旁边的 `_internal` 目录，双击 **`NaiBox.exe`**。
3. 首次使用先在 Windows 的 Wi-Fi 列表连接一次 **SEU-WLAN**，再点「手动认证」完成校园网登录。
4. 打开面板底部「后台监测」即可记录网络质量。需要自动认证时再开启相应开关，按提示保存账号。查询账单时另行在学校统一认证窗口登录。

关闭面板后监测会继续运行，单击托盘图标可重新打开。要完全退出，先关掉「后台监测」，等托盘图标消失，再关闭面板。

## 更新与卸载

- **更新**　完全退出旧版，备份旧程序目录，将新版完整解压到原路径后重新启动。避免混用两版的 `_internal`。若更换目录，在设置中重新开启「登录 Windows 后启动监测」。
- **卸载**　关闭登录后启动。如需删除保存的凭据，先在设置中选择「停用并删除凭据」。完全退出后删除程序目录。日志、浏览器登录状态和偏好设置会保留在当前 Windows 用户下。
- **从源码版切换**　先关闭源码版的登录后启动和监测，再退出面板。两版共用 Windows 凭据和偏好设置，日志、自动认证开关和自助服务登录状态分开存放。首次使用发布版需重新启用自动认证并登录自助服务。

## 数据与隐私

自动认证密码保存在 Windows 凭据管理器。发布版将日志和状态写入 `%LOCALAPPDATA%\SEU-WLAN`，账户查询使用独立的 `SelfServiceEdge` 子目录。请勿分享浏览器配置或原始日志，报修时可从「统计 → 记录」导出脱敏报告。

[使用手册与故障排查](docs/guide.md) · [源码运行、打包与版本发布](docs/release.md) · [第三方组件](licenses/README.md)

## 许可协议

NaiBox 原创代码和文档采用 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE)。该许可对 Anthropic 及协议所列相关方设有限制，属于源码可用许可，不符合 [OSI 开源定义](https://opensource.org/osd)第 5 条。第三方组件沿用各自的许可证。
