"""Translate Ctrl+Enter to wmux's native Ctrl+Shift+Enter while wmux is focused."""

import ctypes as c
from ctypes import wintypes as w
from pathlib import Path
import sys


user = c.WinDLL("user32", use_last_error=True)
kernel = c.WinDLL("kernel32", use_last_error=True)
user.GetForegroundWindow.restype = w.HWND
kernel.OpenProcess.restype = w.HANDLE
kernel.QueryFullProcessImageNameW.argtypes = (w.HANDLE, w.DWORD, w.LPWSTR, c.POINTER(w.DWORD))
kernel.CloseHandle.argtypes = (w.HANDLE,)
user.GetAsyncKeyState.restype = w.SHORT
WM_HOTKEY, MOD_CONTROL, MOD_NOREPEAT = 0x312, 2, 0x4000
CTRL, SHIFT, ENTER = 0x11, 0x10, 0x0D


def wmux_window():
    window = user.GetForegroundWindow()
    pid = w.DWORD()
    user.GetWindowThreadProcessId(w.HWND(window), c.byref(pid))
    process = kernel.OpenProcess(0x1000, False, pid.value)  # Query limited information
    if process:
        try:
            size = w.DWORD(32768)
            path = c.create_unicode_buffer(size.value)
            if kernel.QueryFullProcessImageNameW(process, 0, path, c.byref(size)):
                if Path(path.value).name.lower() == "wmux.exe":
                    return window
        finally:
            kernel.CloseHandle(process)
    return None


def zoom(window):
    # The user may have released Ctrl before Windows dispatched WM_HOTKEY.
    held = user.GetAsyncKeyState(CTRL) < 0
    if window != user.GetForegroundWindow():
        return
    if not held:
        user.keybd_event(CTRL, 0, 0, 0)
    user.keybd_event(SHIFT, 0, 0, 0)
    user.keybd_event(ENTER, 0, 0, 0)
    user.keybd_event(ENTER, 0, 2, 0)
    user.keybd_event(SHIFT, 0, 2, 0)
    if not held:
        user.keybd_event(CTRL, 0, 2, 0)


def main():
    window = wmux_window()
    if not window:
        sys.exit("Run this from a focused wmux terminal.")
    if sys.stdout:
        print("Ctrl+Enter zoom enabled for this wmux window. Press Ctrl+C here to stop.", flush=True)
    registered = False
    msg = w.MSG()
    try:
        while user.IsWindow(w.HWND(window)):
            active = user.GetForegroundWindow() == window
            if active and not registered:
                if not user.RegisterHotKey(None, 1, MOD_CONTROL | MOD_NOREPEAT, ENTER):
                    raise c.WinError(c.get_last_error())
                registered = True
            elif not active and registered:
                user.UnregisterHotKey(None, 1)
                registered = False
            while user.PeekMessageW(c.byref(msg), None, WM_HOTKEY, WM_HOTKEY, 1):
                if registered and msg.wParam == 1:
                    zoom(window)
            user.MsgWaitForMultipleObjects(0, None, False, 50, 0x0080)
    except KeyboardInterrupt:
        pass
    finally:
        if registered:
            user.UnregisterHotKey(None, 1)


if __name__ == "__main__":
    main()
