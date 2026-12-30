"""Small cross-platform interprocess lock for client state and SSH setup."""
from contextlib import contextmanager
import os
import time


@contextmanager
def locked(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            end = time.monotonic() + 150
            while True:
                try:
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError:
                    if time.monotonic() >= end:
                        raise TimeoutError("Another workstation connection is taking too long")
                    time.sleep(.15)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
        yield
