r"""
## Remap keys in windows
remaps pgup<->home, pgdn<->end, capslock->end
needs pyton and pynput globally installed

## to add to startup (change paths)
```powershell
$startup = [Environment]::GetFolderPath("Startup")

$shortcut = (New-Object -ComObject WScript.Shell).CreateShortcut("$startup\KeyRemapper.lnk")

$shortcut.TargetPath = "C:\Windows\pyw.exe"
$shortcut.Arguments = '"C:\Users\<name>\Documents\projects\key\src\key\__init__.py"'
$shortcut.WorkingDirectory = "C:\Users\<name>\Documents\projects\key"

$shortcut.Save()
```
"""

from pynput import keyboard

# Windows virtual-key codes -> replacement keys
remap = {
    0x14: keyboard.Key.esc,        # Caps Lock -> Escape
    0x21: keyboard.Key.home,       # Page Up -> Home
    0x24: keyboard.Key.page_up,    # Home -> Page Up
    0x22: keyboard.Key.end,        # Page Down -> End
    0x23: keyboard.Key.page_down,  # End -> Page Down
}

controller = keyboard.Controller()


def filter_key(msg, data):
    vk = data.vkCode
    if vk not in remap or (data.flags & 0x10):
        return True

    key = remap[vk]
    if msg in (0x100, 0x104):
        controller.press(key)
        # print(f'DOWN: 0x{vk:02X} -> {key}', flush=True)
    elif msg in (0x101, 0x105):
        controller.release(key)
        # print(f'UP:   0x{vk:02X} -> {key}', flush=True)
    else:
        return True

    # Must suppress AFTER injecting; this raises internally.
    listener.suppress_event()


listener = keyboard.Listener(win32_event_filter=filter_key)
print('Remapping active. Ctrl+C to stop.', flush=True)
listener.start()
listener.join()
