from multiprocessing import Process, Queue


def print_jobs(name, jobs, out):
    out.put((name, sum(jobs)))
    out.put(None)


if __name__ == "__main__":
    printers = {"alpha": [3, 5], "beta": [10], "gamma": [2, 2, 2]}
    out = Queue()
    processes = [Process(target=print_jobs, args=(n, j, out)) for n, j in printers.items()]
    for process in processes:
        process.start()

    totals = []
    finished = 0
    while finished < len(processes):
        item = out.get()
        if item is None:
            finished += 1
        else:
            totals.append(item)

    for process in processes:
        process.join()
    print(sorted(totals))
    print([process.exitcode for process in processes])
