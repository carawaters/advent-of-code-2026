from numpy import loadtxt, unique, prod
from sys import argv

data_path = argv[1]  # Get the data file path from command line arguments

def top_three_counts(arr):
    """Finds the top three most frequent codes in the given array and their counts.

    Args:
        arr (np.array): The input array of codes.

    Returns:
        tuple: A tuple containing the top three codes and their counts.
    """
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