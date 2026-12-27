"""Install the replay's seccomp restrictions before executing a command inside Bubblewrap."""

import ctypes
import errno
import os
import socket
import sys

# SCMP_ACT_ALLOW and SCMP_ACT_ERRNO(EPERM) from <seccomp.h>.
ALLOW = 0x7FFF0000
DENY = 0x00050000 | errno.EPERM
BLOCKED = (
    "socket", "connect", "bind", "listen", "accept", "accept4", "sendto",
    "sendmsg", "sendmmsg", "recvmsg", "recvmmsg", "recvfrom", "socketcall",
    "io_uring_setup", "ptrace", "mount", "unshare", "setns",
)

sc = ctypes.CDLL("libseccomp.so.2")
sc.seccomp_init.restype = ctypes.c_void_p
ctx = ctypes.c_void_p(sc.seccomp_init(ALLOW))
if not ctx:
    raise SystemExit("Cannot initialize seccomp")
for name in BLOCKED:
    number = sc.seccomp_syscall_resolve_name(name.encode())
    if number >= 0 and sc.seccomp_rule_add(ctx, DENY, number, 0) != 0:
        raise SystemExit("Cannot block " + name)
if sc.seccomp_load(ctx) != 0:
    raise SystemExit("Cannot load seccomp filter")

try:
    socket.socket()
except OSError as exc:
    if exc.errno != errno.EPERM:
        raise
else:
    raise SystemExit("Unexpected network access")
os.execvp(sys.argv[1], sys.argv[1:])
