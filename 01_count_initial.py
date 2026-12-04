def count_initial(words, initial):
    count = 0
    for word in words:
        if word.lower().startswith(initial.lower()):
            count = count + 1
    return count


tokens = ["Berg", "baum", "Tal", "Brot"]
print(count_initial(tokens, "b"))
