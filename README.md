# A small text engine
# Version V2
# version saved in version.txt
# API:
import rapris - import the lib
root = rapris.Rap(x, y, empty) - exemple x = 5 and empty "#" and y = 1: #####

root have a .inf(second in tick, [list functions every tick]) - a infinity loop and start func with now tick

in loop: coll func --> func every tick

root.vis(before, after) - render map with text before and after

you can change map root.map(x, y, empty)

a = rapris.obj(x, y, l) - create obj with first letter from l in str

you can move obj - obj.move(x, y)

obj.is_coll(func) - start func when obj coll with other obj

obj.anim(root, [sym list], time anim tick, before, after) - anim obj

rapris.sign(tx, tm, _end) - typewriter print tx in tm sec with end

rapris.menu([list], text_before) - menu and return (item, index)

rapris.clear() - clear all

rapris.wait(tm) - wait a tm

rapris.coll(target) - return or False or touched onj

rapris.correct_coll(target, target2): - return True or False
