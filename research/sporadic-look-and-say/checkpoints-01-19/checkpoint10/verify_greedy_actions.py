from greedy_bridge import discover,shell,algebra,frame_adapt
from apply_six import Six,audit
N,C=discover();data=shell(N,C);algebra.build=lambda:data
B=algebra.Algebra();frame_adapt(B)
audit(Six(B,descriptor="six_generators_greedy.json"))
