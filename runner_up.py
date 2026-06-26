n = int(input())
arr = map(int, input().split())

unique_score = set(arr)

sorted_scores = sorted(list(unique_score))
print(sorted_scores[-2])