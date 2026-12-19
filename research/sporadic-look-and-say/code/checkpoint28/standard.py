def build():
    return 11,[((i,-j) if i else (-j,))*(2+(i==max(0,j-3))) for j in range(1,12) for i in range(j)]+[(-1,4,2,5,-3,6,1,4,-2,5,3,6)*5],None

result=build()
