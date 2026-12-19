def build():
    return 11,[((i,-j) if i else (-j,))*(2+(i==max(0,j-3))) for j in range(1,12) for i in range(j)]+[(4,-1,-3,2,5,-2,1,3,6)*4],None

result=build()
