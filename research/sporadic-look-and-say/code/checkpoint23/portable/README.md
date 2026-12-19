# Checkpoint 23 portable conditional Monster constructor

From the [project folder](../../../README.md), run `bash code/reproduce.sh linear` to assemble the shared modules. In the printed output directory, enter `checkpoint23/portable/` and run with Python 3.12 and the pinned NumPy/SymPy versions:

    python -m pip install -r requirements.txt
    OPENBLAS_NUM_THREADS=1 python constructor.py

No previous research modules or precomputed data are necessary. The program builds the code, lattice and graded space as in CP22, derives the five normalized algebra parameters from local product comparisons, and recovers the sixth action by recursive paired multiplication. It maintains the same first five group actions. The group identification is inherited from the classical Griess construction and earlier verified comparison.

Use from Python:

    from constructor import Six, A
    from griess_family import product, inner
    S = Six()
    u = {A(0,1): 1}
    print(S.B.parameters)
    print(S.apply(5,u))
    print(product(S.B,u,u))     # 64 times normalized product

The generator indices are 0–5. The last is the recovered exchange. Input assumptions include the geometric branch, metric, normalized invariant product family and coarse exchange requirement. The code does not yet generate these assumptions from one universal rule. The separate research handoff has the full historical equivalence and negative controls. No previous checkpoint, direct frame-exchange formula or numerical parameter tuple is loaded.
