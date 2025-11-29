def schedule(tasks):
    # tasks: list of dicts: {id, arrival, burst}
    tasks_sorted = sorted(tasks, key=lambda t: t['arrival'])
    time = 0
    gantt = []
    tat = {}
    wt = {}
    total_busy = 0
    for t in tasks_sorted:
        start = max(time, t['arrival'])
        finish = start + t['burst']
        gantt.append({'id': t['id'], 'start': start, 'end': finish})
        tat[t['id']] = finish - t['arrival']
        wt[t['id']] = start - t['arrival']
        total_busy += t['burst']
        time = finish
    makespan = time
    cpu_util = total_busy / max(makespan, 1)
    return {'gantt': gantt, 'tat': tat, 'wt': wt, 'cpu_util': cpu_util}