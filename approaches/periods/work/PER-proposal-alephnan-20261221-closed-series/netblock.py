import ctypes as c,errno,os,socket,sys
sc=c.CDLL('libseccomp.so.2')
sc.seccomp_init.restype=c.c_void_p
ctx=c.c_void_p(sc.seccomp_init(0x7fff0000))
assert ctx
for name in ['socket','connect','bind','listen','accept','accept4','sendto','sendmsg','recvmsg','sendmmsg','recvfrom','socketcall','io_uring_setup','ptrace','mount','unshare','setns']:
    num=sc.seccomp_syscall_resolve_name(name.encode())
    if num<0: continue
    assert sc.seccomp_rule_add(ctx,0x00050000|errno.EPERM,num,0)==0
assert sc.seccomp_load(ctx)==0
try: socket.socket()
except OSError as ex: assert ex.errno==errno.EPERM
else: raise SystemExit('unexpected network access')
os.execvp(sys.argv[1],sys.argv[1:])
