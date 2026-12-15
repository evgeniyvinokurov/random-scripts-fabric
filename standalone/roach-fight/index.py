import curses
import json

import roaches
import tatami

stdscr = curses.initscr()
roacheslist = []
curses.cbreak()
stdscr.keypad(1)
outstr = 7

def intro():
    stdscr.addstr(0,5,"----==== Simple ROACH FIGHT ====-----")
    stdscr.addstr(2,10,"Hit 'p' to add new cockroach")
    stdscr.addstr(3,10,"Hit 'f' to start fight")
    stdscr.addstr(4,10,"Hit 'q' to quit")
    stdscr.addstr(5,10,"")
    stdscr.addstr(6,10,"")

intro()
key = ''
while key != ord('q'):
    key = stdscr.getch()
    if key == ord("p"):
        if len(roacheslist) == 0:
            stdscr.clear()
            stdscr.refresh()
            outstr = 7
            intro()
        roach = roaches.getroach()
        roacheslist.append(roach)
        stdscr.addstr(outstr,10, json.dumps(roach))
        outstr += 2
    if key == ord("f"):
        if len(roacheslist) > 1:
            winner = tatami.fight(roacheslist)
            stdscr.addstr(outstr,10, "winner")
            outstr += 2
            stdscr.addstr(outstr,10, json.dumps(winner))
            outstr += 2
            roacheslist = []
    if key == ord("q"):
        curses.nocbreak()
        stdscr.keypad(False)
        curses.echo()

curses.endwin()
