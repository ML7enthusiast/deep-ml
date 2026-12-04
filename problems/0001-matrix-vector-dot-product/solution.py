def matrix_dot_vector(a: list[list[int | float]], b: list[int | float]) -> list[int | float] | int:
    if not a or len(a[0]) != len(b):
        return -1

    result = []
    for row in a:
        total = sum(x * y for x, y in zip(row, b))
        result.append(total)

    return result

       

        
    
    
    
    pass 