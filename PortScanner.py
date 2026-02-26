import socket
import time
import threading
from queue import Queue

socket.setdefaulttimeout(0.55)
thread_lock = threading.Lock()

print('='*110)
print('-'*110)
RESET = "\033[0m"

asciiThing = r"""_________ .__          .__          __                .__                   __________      ___.   .__        
\_   ___ \|  |_________|__| _______/  |_  ____ ______ |  |__   ___________  \______   \ ____\_ |__ |__| ____  
/    \  \/|  |  \_  __ \  |/  ___/\   __\/  _ \\____ \|  |  \_/ __ \_  __ \  |       _//  _ \| __ \|  |/    \ 
\     \___|   Y  \  | \/  |\___ \  |  | (  <_> )  |_> >   Y  \  ___/|  | \/  |    |   (  <_> ) \_\ \  |   |  \
 \______  /___|  /__|  |__/____  > |__|  \____/|   __/|___|  /\___  >__|     |____|_  /\____/|___  /__|___|  /
        \/     \/              \/              |__|        \/     \/                \/           \/        \/ 
"""

def gradient_color(step, total):
    start = 45   # green
    end = 42     # blue
    color = int(start + (end - start) * (step / total))
    return f"\033[38;5;{color}m"

def banner():
    total_chars = len(asciiThing.replace("\n", ""))
    step = 0

    for char in asciiThing:
        if char == "\n":
            print()
        else:
            print(f"{gradient_color(step, total_chars)}{char}{RESET}", end="")
            step += 1

banner()

print('-'*110)
print('='*110)
print("Advanced Port Scanner Thingy to find the Death Star's weakness")
print('='*50)
target_IP = input('Where is the Death Star?: ')
port_start = eval(input('Sweep start point: '))
port_stop = eval(input('Sweep end point: '))
print('-'*50)

print('''    .-.__        .-.  ___
    |_|  '--.-.-(   \\/\\;;\\_ .-._______.-.
    (-)___     \\ \\ .-\\ \\;;\\(   \\       \\ \\
     Y    '---._\\_((Q)) \\;;\\ .-\\     __(_)
     I           __'-' / .--.((Q))---'    \\,
     I     ___.-:    \\|  |   \\'-'_          \\
     A  .-'      \\ .-.\\   \\   \\ \\ '--.__     '\\
     |  |____.----((Q))\\   \\__|--\\_      \\     '
        ( )        '-'  \\_  :  \\-' '--.___\\
         Y                \\  \\  \\       \\(_)
         I                 \\  \\  \\         \\,
         I                  \\  \\  \\          \\
         A                   \\  \\  \\          '\\
         |                    \\  \\__|           '
                               \\_:.  \\
                                 \\ \\  \\
                                  \\ \\  \\
                                   \\_\\_|
''')
print('Scanning for open ports...\nTarget =', target_IP)
print('Target range:', str(port_start) + ':' + str(port_stop))
print('-'*50)
print('-'*50)
print('/\\'*25)
print('-'*50)

def portscan(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        conx = s.connect((target_IP, port))
        with thread_lock:
            print(port, 'is open')
        conx.close()
    except:
        pass


def portThreader(q):
    while True:
        thisPortToScan = q.get()
        portscan(thisPortToScan)
        q.task_done()

q = Queue()
startTime = time.time()
for x in range(200):
    t = threading.Thread(target=portThreader, args=(q,))
    t.daemon = True
    t.start()

for thisPort in range(port_start, port_stop):
    q.put(thisPort)

q.join()
endTime = time.time() - startTime
print('-' * 50)
print(round(endTime,2), 'seconds to complete Deathstar port scan')
print('-'*50)
print('''                                 ,/~'| ---_____
     __                          ;_'/   ___              --~~LL~~--
   :/=|=L==--{-                                             /~~\\-
   /=\\|_                   ----------   __________          \\__/-
__;-----)                             _=~~~_||_~~~~=_    --__YY__--
~~|~~~~~~|------_______                   /\\__/\\_
__|______|------~~~~~~~       ------     ( (__) )
~~;-----)                                 \\/__\\/~
   \\=/|~                  -------    ~=____ || ____=~        _~~=_
   :\\=|==--{-                           ~~~~~~~~~~         / /=  ~~= --
     ~~                                                     | , ;` '|--''')
