"""Windows controls limited to the saved SEU-WLAN profile."""
import re
import time

from diagnose import SSID, field, run


def wlan(*args):
    result = run('netsh', 'wlan', *args)
    if result.returncode:
        raise RuntimeError('无线操作失败，请检查 WLAN 和配置权限')
    return result.stdout.decode('oem', 'replace')


def status():
    raw = wlan('show', 'interfaces')
    adapters = []
    for part in re.split(r'(?mi)(?=^[ \t]*(?:Name|名称)[ \t]*[:：])', raw):
        name = field(part, 'Name|名称')
        if name:
            adapters.append((name, field(part, 'SSID')))
    if not adapters:
        raise RuntimeError('未找到无线网卡')
    name, current = next((a for a in adapters if a[1] == SSID), adapters[0])
    try:
        profile = wlan('show', 'profiles', 'name=' + SSID, 'interface=' + name)
    except RuntimeError:
        return name, current, None
    mode = field(profile, 'Connection mode|连接模式').lower()
    auto = True if mode.startswith(('connect auto', '自动')) else (
        False if mode.startswith(('connect manual', '手动')) else None)
    return name, current, auto


def change(action, expected):
    name, current, auto = status()
    if (name, current, auto) != expected:
        raise RuntimeError('无线状态已变化，请重试')
    interface = 'interface=' + name
    profile = 'name=' + SSID
    if action in ('auto', 'manual') and auto is not None:
        wlan('set', 'profileparameter', profile, interface, 'connectionmode=' + action)
        updated = status()
        if updated[2] != (action == 'auto'):
            raise RuntimeError('无法更改 Windows 自动连接设置')
        return updated
    if action == 'disconnect' and current == SSID:
        wlan('disconnect', interface)
    elif action == 'connect' and current != SSID:
        wlan('connect', profile, 'ssid=' + SSID, interface)
    else:
        raise RuntimeError('当前连接状态不支持此操作')
    for _ in range(12):
        time.sleep(.5)
        updated = status()
        if (updated[1] == SSID) == (action == 'connect'):
            return updated
    raise RuntimeError('未确认连接变化，请检查无线信号和已保存的网络')
