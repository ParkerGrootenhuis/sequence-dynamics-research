import json,copy
from prove import prove
from verify_state import check
S=json.load(open('states.json'))
bad=0
def tryit(S,name,f):
    try:f();print('NOT CAUGHT',name)
    except AssertionError as e:print('caught:',name,str(e)[:70])
A=copy.deepcopy(S);A[5]['T']=(15,20,-5);tryit(A,'wrong T5',lambda:prove(A,4,8,False))
A=copy.deepcopy(S);del A[4]['pts'][3];tryit(A,'point dropped from state 4 (search)',lambda:prove(A,4,8,False));tryit(A,'point dropped from state 4 (state)',lambda:check(A,3,8))
A=copy.deepcopy(S);A[4]['pts'][5]=(3,-3+1);tryit(A,'point moved in state 4 (state)',lambda:check(A,3,8))
# skip a collision: claim 2->4 directly, must report the extra collision 3
B=[S[0],S[1],S[2],S[4]];tryit(B,'collision 3 omitted',lambda:prove(B,2,8,False))
