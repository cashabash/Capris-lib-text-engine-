## API ##
# import rapris - import the lib
# root = rapris.Rap(x, y, empty) - exemple x = 5 and empty "#" and y = 1: #####
# root have a .inf(second in tick, [list functions every tick]) - a infinity loop and start func with now tick
# in loop: coll func --> func every tick
# root.vis(before, after) - render map with text before and after
# you can change map root.map(x, y, empty)
# a = rapris.obj(x, y, l) - create obj with first letter from l in str
# you can move obj - obj.move(x, y)
# obj.is_coll(func) - start func when obj coll with other obj
# obj.anim(root, [sym list], time anim tick, before, after) - anim obj
# rapris.sign(tx, tm, _end) - typewriter print tx in tm sec with end
# rapris.menu([list], text_before) - menu and return (item, index)
# rapris.clear() - clear all
# rapris.wait(tm) - wait a tm
# rapris.coll(target) - return or False or touched onj
# rapris.correct_coll(target, target2): - return True or False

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
class Rap:
    def __init__(self, x=10, y=5, empty="#", bk=True):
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
        while bk:
            time.sleep(tick)
            wt += 1
            if len(_coll_map) > 0:
                for o in _coll_map:
                    if coll(o[0]) != False:
                        o[1]()
            if len(l_func) > 0:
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
    def inf_break(self):
        self.bk = False
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
def wait(tm):
    time.sleep(tm)
def coll(_self):
    for obj in _map:
        if [obj.x, obj.y] == [_self.x, _self.y] and _self != obj:
            return obj
    return False
def corect_coll(_self, obj):
    if [obj.x, obj.y] == [_self.x, _self.y]:
            return True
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
        def anim(self, root=Rap(), vis=[""], times="1", before="", after=""):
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
