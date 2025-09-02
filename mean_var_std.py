import numpy as np

def calculate(list):
    if len(list) < 9:
        raise ValueError("List must contain nine numbers.")
    else:
        list_matrix = np.array([
            [list[0], list[1], list[2]],
            [list[3], list[4], list[5]],
            [list[6], list[7], list[8]],
        ])
        
        calculations = {
          'mean': [list_matrix.mean(axis=0).tolist(), list_matrix.mean(axis=1).tolist(), list_matrix.mean().tolist()],
          'variance': [list_matrix.var(axis=0).tolist(), list_matrix.var(axis=1).tolist(), list_matrix.var().tolist()],
          'standard deviation': [list_matrix.std(axis=0).tolist(), list_matrix.std(axis=1).tolist(), list_matrix.std().tolist()],
          'max': [list_matrix.max(axis=0).tolist(), list_matrix.max(axis=1).tolist(), list_matrix.max().tolist()],
          'min': [list_matrix.min(axis=0).tolist(), list_matrix.min(axis=1).tolist(), list_matrix.min().tolist()],
          'sum': [list_matrix.sum(axis=0).tolist(), list_matrix.sum(axis=1).tolist(), list_matrix.sum().tolist()]
        }
    return calculations