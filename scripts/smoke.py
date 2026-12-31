# 疑似端末で起動し、描画と q での終了を確かめる
import fcntl,os,pty,select,struct,sys,termios,time
pid,fd=pty.fork()
if pid==0:
    os.environ.update(TERM='xterm-256color',COLORTERM='truecolor'); time.sleep(.3); os.execv(sys.argv[1],sys.argv[1:])
fcntl.ioctl(fd,termios.TIOCSWINSZ,struct.pack('HHHH',40,110,0,0))
out=b''; end=time.time()+15; sent=False
while time.time()<end:
    if select.select([fd],[],[],.5)[0]:
        try: b=os.read(fd,65536)
        except OSError: break
        if not b: break
        out+=b
    if not sent and '師走'.encode() in out and '終了'.encode() in out: os.write(fd,b'q'); sent=True
else: os.kill(pid,9)
rc=os.waitstatus_to_exitcode(os.waitpid(pid,0)[1])
print('描画:',sent,'終了コード:',rc); sys.exit(0 if sent and rc==0 else 1)
