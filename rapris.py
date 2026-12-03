# ubdate
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request

REMOTE_VERSION_URLS = [
    "https://raw.githubusercontent.com/cashabash/Capris-lib-text-engine-/main/version.txt",
    "https://raw.githubusercontent.com/cashabash/Capris-lib-text-engine-/master/version.txt",
]
REPO_URL = "git+https://github.com/cashabash/Capris-lib-text-engine-.git"
PACKAGE_NAME = "capris"
LOCAL_VERSION_FILE = Path(__file__).with_name("version.txt")


def get_remote_version() -> str | None:
    for url in REMOTE_VERSION_URLS:
        try:
            with urllib.request.urlopen(url, timeout=10) as resp:
                return resp.read().decode("utf-8").strip()
        except urllib.error.URLError:
            continue
    return None


def get_local_version() -> str:
    if LOCAL_VERSION_FILE.exists():
        return LOCAL_VERSION_FILE.read_text(encoding="utf-8").strip()
    return ""


def update_library() -> None:
    subprocess.run(
        [sys.executable, "-m", "pip", "uninstall", "-y", PACKAGE_NAME],
        check=False,
    )
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "--no-cache-dir", "--force-reinstall", REPO_URL],
        check=True,
    )


def check_and_update() -> bool:
    remote_ver = get_remote_version()
    if not remote_ver:
        print("Не вдалося отримати version.txt з GitHub.")
        return False

    local_ver = get_local_version()
    if remote_ver == local_ver:
        print(f"Версія актуальна ({local_ver}). Оновлення не потрібне.")
        return False

    print(f"Знайдено нову версію: {remote_ver} (поточна: {local_ver or 'немає'}). Оновлюю...")
    update_library()
    LOCAL_VERSION_FILE.write_text(remote_ver + "\n", encoding="utf-8")
    print("Оновлення завершено.")
    return True


if __name__ == "__main__":
    check_and_update()
    

## API ##
# import capris - import the lib
# root = capris.Cp(x, y, empty) - exemple x = 5 and empty "#" and y = 1: #####
# root have a .inf(second in tick, [list functions every tick]) - a infinity loop and start func with now tick
# in loop: coll func --> func every tick
# root.vis(before, after) - render map with text before and after
# you can change map root.map(x, y, empty)
# a = capris.obj(x, y, l) - create obj with first letter from l in str
# you can move obj - obj.move(x, y)
# obj.is_coll(func) - start func when obj coll with other obj
# obj.anim(root, [sym list], time anim tick, before, after) - anim obj
# capris.sign(tx, tm, _end) - typewriter print tx in tm sec with end
# capris.menu([list], text_before) - menu and return (item, index)
# capris.clear() - clear all
# capris.wait(tm) _ wait a tm

import time
import os
_map = []
_coll_map = []
_empty = ""
def sign(tx, tm=1, _end=""):
    _all = ""
    for let in tx:
        _all += let
        print(_all + "_", end="\r")
        time.sleep(tm / len(tx))
    print(tx, end=f" {_end}")
class Cp:
    def __init__(self, x=10, y=5, empty="#"):
        self.x = x
        self.y = y
        self.empty = empty
        __empty = empty
    def map(self, x, y, empty=_empty):
        self.x = x
        self.y = y
        self.empty = empty
    def inf(self, tick, l_func):
        wt = 0
        while True:
            time.sleep(tick)
            wt += 1
            for o in _coll_map:
                if coll(o[0]) != False:
                    o[1]()
            for f in l_func:
                f(wt)
    def vis(self, before="", after=""):
        print(str(before))
        clear()
        if before != "":
            print(str(before))
        for y in range(self.y):
            for x in range(self.x):
                is_act = True
                pl = ""
                for i in range(len(_map)):
                    _id = (len(_map) - 1) - i
                    obj = _map[_id]
                    if [obj.x, obj.y] == [x, y] and is_act:
                        pl = obj.letter
                        is_act = False
                if pl == "":
                    print(self.empty, end="")
                else:
                    print(pl, end="")
            print(end="\n")        
        if after != "":
            print(str(after))    
            
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
def wait(tm):
    time.sleep(tm)    
def coll(_self):
    for obj in _map:
        if [obj.x, obj.y] == [_self.x, _self.y] and _self != obj:
            return obj
    return False
class obj:
        def __init__(self, x=0, y=0, l="@"):
            self.x = x
            self.y = y
            self.letter = l[0]
            _map.append(self)
        def is_coll(self, _func):
            _coll_map.append([self, _func])
        def move(self, _x, _y):
            self.x += _x
            self.y += _y
        def anim(self, root=Cp(), vis=[""], times="1", before="", after=""):
            b_type = self.letter
            for anim in vis:
                sym = anim[0]
                self.letter = sym
                Cp.vis(before, after)
                time.sleep(times)
            self.letter = b_type    
            root.vis(before, after)
#
def menu(List, text_before):
    clear()
    print(f"-= {text_before} =-")
    for i in range(len(List)):
        print(f"{i + 1}.", List[i])
    nx = True
    while nx:
        try:
            ans = -1
            while len(List) < ans or ans < 0:
                ans = int(input("Choose: ")) - 1
                if len(List) < ans or ans < 0 :
                    print("pls 1 -", len(List))
            nx = False
        except ValueError:
            print("Please number!")  
        clear()
        return List[ans], ans
            
if __name__ != "__main__":
    print("---- CaprisREBORN ----")
    wait(0.3)
    clear()
if __name__ == "__main__":
    root = Cp(y=1, empty="-")
    a = obj(l="55")
    def coca(tk):
        root.vis()
        m = input(f"tick: {tk}, move: ")
        if m == "skip":
            print("ok")
            wait(2)
    root.inf(0.1, [coca])
