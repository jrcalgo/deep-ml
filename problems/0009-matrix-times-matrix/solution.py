def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    import numpy
    try:
        return numpy.matmul(a, b)
    except:
        return numpy.array(-1)