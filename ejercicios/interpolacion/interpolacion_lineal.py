def interpolacion_lineal(x0, y0, x1, y1, x, x2=None, y2=None):
    m1 = (y1 - y0) / (x1 - x0)
    y = y0 + m1 * (x - x0)
    
    if x2 is not None and y2 is not None:
        m2 = (y2 - y1) / (x2 - x1)
        f_x2_x1_x0 = (m2 - m1) / (x2 - x0)
        error = f_x2_x1_x0 * (x - x0) * (x - x1)
    else:
        error = None
        
    return y, error
