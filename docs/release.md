# 开发、打包与发布

## 首次准备

在 Windows x64 安装 Python 3.14 和 Microsoft Edge。在源码根目录的 PowerShell 执行以下命令。后续迭代沿用这个目录和本地 Git 历史，依赖变动后重新执行安装命令。

~~~powershell
py -3.14 -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-build.txt
.venv/Scripts/python.exe -m playwright install chromium
~~~

仅运行源码可用 requirements.txt。双击 NaiBox.cmd 会优先使用项目的虚拟环境。源码版继续将日志和开关保存在源码根目录，独立浏览器配置在 %LOCALAPPDATA%\SEU-WLAN\SelfService。请勿同时运行源码版和发布版。

## 本地验证

~~~powershell
.venv/Scripts/python.exe -m unittest -v
.venv/Scripts/python.exe build.py
~~~

测试用模拟页面和临时凭据，不提交真实登录。构建会重建 dist/NaiBox，再解压 ZIP 到临时目录验证面板、图标和 Edge，成功后生成以下两个文件。

- dist/NaiBox-windows-x64.zip
- dist/NaiBox-windows-x64.zip.sha256

用 PowerShell 运行 `Get-FileHash .\dist\NaiBox-windows-x64.zip -Algorithm SHA256`，核对结果和同次生成的 .sha256 首列。分发时保留完整 ZIP。发布版包含 Python、Qt、Playwright 驱动和第三方声明，使用系统 Edge。当前构建未做代码签名。

单次诊断用 `.venv/Scripts/python.exe diagnose.py`。前台监测用 `.venv/Scripts/python.exe monitor.py`，停止时追加 `--stop`。监测会按本机设置执行重连与认证。

## 版本迭代

1. 在当前目录修改代码，运行测试并打包。检查 `git status --short` 和 `git diff`，按文件暂存，检查 `git diff --cached` 后提交。日志、开关、work、.venv、build 和 dist 均留在本机。
2. 用 `git remote -v` 确认 origin 指向 [klay7w/NaiBox](https://github.com/klay7w/NaiBox)，然后执行 `git push origin main`。普通提交不会触发发布。
3. 选定正式版本号后给已通过验证的提交打标签。例如 `git tag -a v1.0.1 -m "NaiBox v1.0.1"`，再单独执行 `git push origin v1.0.1`。每个版本使用新标签。
4. GitHub Actions 在 Windows 上执行测试、打包和启动检查，然后创建 Release 草稿。核对变更说明、两个附件和校验值，试用下载包后再点击 **Publish release**。如果 Actions 未启用，可在 Releases 选择同一标签并手动上传本地产出的这两个文件。
5. 从 README 顶部的[固定下载链接](https://github.com/klay7w/NaiBox/releases/latest/download/NaiBox-windows-x64.zip)下载 ZIP，核对校验值。以后各版保持附件名称一致，旧版本在 Releases 中按标签查找。

参考 [GitHub 最新版本链接](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases)、[GitHub CLI 草稿发布](https://cli.github.com/manual/gh_release_create)、[PyInstaller 的目录模式](https://pyinstaller.org/en/stable/operating-mode.html) 和 [Playwright 浏览器通道](https://playwright.dev/python/docs/browsers)。
