FILENAME = "listes.csv"

def read_data(filename):
    l = []
    with open(FILENAME, mode='r', encoding='utf8') as f:
        for line in f:
             numbers = line.strip().split()
             row = [int(x) for x in numbers]
             l.append(row)
    return l

def get_list_k(data, k):
    l=[]
    return l[k]

def get_first(l):
    return l[0]

def get_last(l):
    return l[-1]

def get_max(l):
    return max(l)

def get_min(l):
    return min(l)

def get_sum(l):
    t=0
    for num in l:
        t+=num
    return t

def main():
    pass
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))

if __name__ == "__main__":
    main()
