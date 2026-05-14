from multiprocessing import Process, Queue

def worker(part, q, index):
    result = [x ** 2 for x in part]

    q.put((index, result))


if __name__ == "__main__":

    numbers = [1, 2, 3, 4, 5, 6, 7, 8]

    print("\nИсходный список:")
    print(numbers)

    parts = [
        numbers[:4],
        numbers[4:]
    ]

    q = Queue()

    processes = []

    for i in range(len(parts)):
        p = Process(target=worker, args=(parts[i], q, i))
        processes.append(p)
        p.start()

    results = [None] * len(parts)

    for _ in range(len(parts)):
        index, data = q.get()
        results[index] = data

    for p in processes:
        p.join()

    final_result = []

    for part in results:
        final_result.extend(part)

    print("\nКвадраты чисел:")
    print(final_result)