import os,webbrowser,threading,subprocess,shutil,socket
from pathlib import Path
os.chdir(Path(__file__).parent)
def running(port):
    try:
        with socket.create_connection(('127.0.0.1',port),.5): return True
    except OSError: return False
if __name__=='__main__':
    import uvicorn
    services=[]
    try:
        for exe,port,args in [('ollama',11434,['serve']),('mongod',27017,['--dbpath','mongo_data','--bind_ip','127.0.0.1','--logpath','mongo_data/server.log'])]:
            if shutil.which(exe) and not running(port):
                Path('mongo_data').mkdir(exist_ok=True)
                services.append(subprocess.Popen([exe]+args))
        from main import app
        url='http://127.0.0.1:8765'
        print('Open',url,'• Press Ctrl+C to stop')
        if not running(8765):
            threading.Timer(2,webbrowser.open,args=[url]).start()
            uvicorn.run(app,host='127.0.0.1',port=8765)
        else: print('Port 8765 is already occupied. Close the previous server.')
    finally:
        for p in services:
            if p.poll() is None: p.terminate()

