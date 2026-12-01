from numpy import loadtxt, unique, prod

data_path = r'day1/data/test.txt'

def top_three_counts(arr):
    codes, counts = unique(arr, return_counts=True)
    sorted_indices = counts.argsort()[::-1]
    top_three_codes = codes[sorted_indices][:3]
    top_three_counts = counts[sorted_indices][:3]
    return top_three_codes, top_three_counts

data = loadtxt(data_path, delimiter=' ', dtype=int)

top_codes, top_counts = top_three_counts(data)
multiply_top_three = prod(top_codes)

print("Top three codes:", top_codes)
print("Top three counts:", top_counts)
print("Product of top three codes:", multiply_top_three)