from numpy import loadtxt, unique, prod
from sys import argv

data_path = argv[1]  # Get the data file path from command line arguments
order = argv[2] if len(argv) > 2 else 'desc'  # Get the order from command line arguments, default to 'desc'

def three_counts(arr, order='desc'):
    """Finds the top or bottom three most frequent codes in the given array and their counts.

    Args:
        arr (np.array): The input array of codes.
        order (str): The order in which to sort the codes. Must be 'desc' or 'asc'.

    Returns:
        tuple: A tuple containing the three codes and their counts.
    """
    codes, counts = unique(arr, return_counts=True)
    if order == 'desc':
        sorted_indices = counts.argsort()[::-1]
    elif order == 'asc':
        sorted_indices = counts.argsort()
    else:
        raise ValueError("Order must be 'desc' or 'asc'.")
    three_codes = codes[sorted_indices][:3]
    three_counts = counts[sorted_indices][:3]
    return three_codes, three_counts

data = loadtxt(data_path, delimiter=' ', dtype=int)

top_codes, top_counts = three_counts(data, order=order)
multiply_top_three = prod(top_codes)

if order == 'desc':
    str_order = "top"
else:
    str_order = "bottom"

print(f"{str_order.capitalize()} three codes:", top_codes)
print(f"{str_order.capitalize()} three counts:", top_counts)
print(f"Product of {str_order} three codes:", multiply_top_three)