from flask import Flask, request, jsonify
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)

# ---------------- Bubble Sort ----------------

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

# ---------------- Merge Sort ----------------

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []

    i = j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

# ---------------- Quick Sort ----------------

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = []
    right = []

    for i in arr[:-1]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)

# ---------------- Compare API ----------------

@app.route('/compare', methods=['POST'])
def compare():

    nums = request.json["numbers"]

    start = time.perf_counter()
    bubble_sort(nums)
    bubble = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    merge_sort(nums)
    merge = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    quick_sort(nums)
    quick = (time.perf_counter() - start) * 1000

    return jsonify({
        "bubble": bubble,
        "merge": merge,
        "quick": quick
    })

if __name__ == "__main__":
    app.run(debug=True)