from psyche import relax, compare

if __name__ == '__main__':
    rows = [(0,0,0), (0,1,1), (1,0,1), (1,1,0)]
    for a in (1, 0.5):
        print('Weights:', relax({'A': 9, 'B': 1}, a), 'Errors:', compare(rows))
    print('Expanded errors:', compare(rows, expand=True))
