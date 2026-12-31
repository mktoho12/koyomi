# 疑似端末で日本語と英語の両方で起動し、描画と q での終了を確かめる
import fcntl,os,pty,re,select,struct,sys,termios,time
def run(args,words,env={}):
    pid,fd=pty.fork()
    if pid==0:
        os.environ.update(TERM='xterm-256color',COLORTERM='truecolor',**env); time.sleep(.3); os.execv(sys.argv[1],[sys.argv[1]]+args)
    fcntl.ioctl(fd,termios.TIOCSWINSZ,struct.pack('HHHH',40,110,0,0))
    out=b''; end=time.time()+15; sent=False
    while time.time()<end:
        if select.select([fd],[],[],.5)[0]:
            try: b=os.read(fd,65536)
            except OSError: break
            if not b: break
            out+=b
        if not sent and all(w.encode() in out for w in words): os.write(fd,b'q'); sent=True
    else: os.kill(pid,9)
    rc=os.waitstatus_to_exitcode(os.waitpid(pid,0)[1])
    return sent and rc==0, out.decode(errors='replace')
ja,_=run(['--lang','ja'],['師走','終了'])
en,text=run(['--lang','en'],['December','quit'])
clean=not re.search('[\u3040-\u30ff\u4e00-\u9fff]',text)  # 英語の画面に日本語が混ざらないこと
auto=all(run([],w,{'LC_ALL':l})[0] for l,w in (('ja_JP.UTF-8',['師走']),('en_US.UTF-8',['December'])))
print('日本語:',ja,'英語:',en,'英語だけ:',clean,'自動判定:',auto); sys.exit(0 if ja and en and clean and auto else 1)
