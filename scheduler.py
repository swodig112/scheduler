#!/usr/bin/env python3
from os import system
from itertools import combinations
from copy import deepcopy
from colorama import Fore, Back, Style
# import pandas as pd
import tabulate
from functools import cmp_to_key
from courses import *

system('reset')

MAX_DAYS = 10
MIN_OP_COURSES = 0
MAX_OP_COURSES = 10
def check_days(schedule):
    l = [0] * 5
    for i in schedule:
        for j in i.times:
            l[j // 10] = 1
    if sum(l) > MAX_DAYS:
        return True
    return False

def compare(a, b):
    c = 0
    d = 0
    for i in a:
        c += i.vahed
    for j in b:
        d += j.vahed
    if c > d:
        return 1
    elif c == d:
        return 0
    return -1
    

combs = []
for i in range(MIN_OP_COURSES, MAX_OP_COURSES):
    combs += combinations(optional_courses, i)
valids = []
for comb in combs:
    f = True
    if check_days(mandatory_courses + list(comb)):
        f = False
    for c1 in comb:
        for c2 in mandatory_courses:
            if c2.conflicts(c1):
                f = False
    for c1 in comb:
        for c2 in comb:
            if c1 == c2:
                continue
            elif c1.name == c2.name:
                f = False
            elif c1.conflicts(c2):
                f = False   
    if f:
        valids.append(comb)

valids.sort(key=cmp_to_key(compare))
odf = [[''] * 5 for i in range(4)]
for i in mandatory_courses:
    for j in i.times:
        odf[j % 10 - 1][j // 10] = i

def color(val):
    if val == '':
        return 'color:black;'
    if val in columns:
        return 'color:green;'
    return 'color:white;'

columns = ['Shanbeh', 'Yekshanbeh', 'Doshanbeh', 'Seshanbeh', 'Chaharshanbeh']
for i in range(len(columns)):
    columns[i] = Fore.MAGENTA + columns[i] + Style.RESET_ALL
# print(df)
for i in range(len(valids)):
    # print("<br>Schedule {0}:".format(i))
    print(Fore.RED + "Schedule {0}:".format(i))
    s = Course('', [], 0)
    for j in list(valids[i]) + mandatory_courses:
        s = s + j
    # print("<br>Vaheds:", str(s.vahed), '<br>')
    print(Fore.BLUE + "Vaheds:", str(s.vahed))
    # print(sum(mandatory_courses + list(valids[i])))
    print(Style.RESET_ALL, end='')
    df = deepcopy(odf)
    for j in valids[i]:
        # print(j.name, j.times)
        for k in j.times:
            df[k % 10 - 1][k // 10] = j
    # df = pd.DataFrame(df, columns = columns)
    # df.style.set_properties(**{'border-color': 'black', 'color': 'red'})
    # df = df.style.map(color)

    # print(df)
    print(tabulate.tabulate(df, headers=columns, tablefmt='grid'))
    print()
