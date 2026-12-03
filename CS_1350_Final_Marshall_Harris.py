#Problem 1 Word counter
def word_count(text):
    words = text.lower().split()

    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return counts


print(word_count("The cat and the hat and THE bat"))
print(word_count(""))




#Problem 2 Playlist Comparison
def compare_playlists(a, b):
    set_a = set(a)
    set_b = set(b)

    both = sorted(set_a & set_b)
    only_a = sorted(set_a - set_b)
    only_b = sorted(set_b - set_a)

    return {
        "both": both,
        "only_a": only_a,
        "only_b": only_b
    }


a = ["Yesterday", "Imagine", "Hello", "Imagine"]
b = ["Hello", "Respect", "Yesterday", "Jolene"]

print(compare_playlists(a, b))


#Problem 5 Sum of digits
def sum_digits(n):

    # Base case
    if n == 0:
        return 0

    # Recursive case
    return (n % 10) + sum_digits(n // 10)


print(sum_digits(4986))
print(sum_digits(4567))
print(sum_digits(7))
print(sum_digits(0))


