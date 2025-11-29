# app.py
from flask import Flask, request, jsonify
from firebase_util import get_db_root, init_firebase
import os
from scheduler import fcfs, sjf, rr, hrrn

app = Flask(__name__)

# initialize firebase (lazy)
init_firebase()

DB = get_db_root()

@app.route("/task/add", methods=["POST"])
def add_task():
    data = request.get_json()
    # expect {id, arrival, burst} or without id (we'll assign)
    tasks_ref = DB.child('tasks')
    if 'id' not in data:
        # push and use key
        new_ref = tasks_ref.push({
            'arrival': data['arrival'],
            'burst': data['burst']
        })
        tid = new_ref.key
        # update id in entry
        tasks_ref.child(tid).update({'id': tid})
        return jsonify({'status': 'ok', 'id': tid})
    else:
        tasks_ref.push(data)
        return jsonify({'status': 'ok'})

@app.route("/task/list", methods=["GET"])
def list_tasks():
    tasks = DB.child('tasks').get()
    # tasks is a dict of keys->obj or None
    out = []
    if tasks:
        for key, val in tasks.items():
            out.append({
                'id': val.get('id', key),
                'arrival': float(val['arrival']),
                'burst': float(val['burst'])
            })
    # sort by arrival
    out = sorted(out, key=lambda t: t['arrival'])
    return jsonify(out)

@app.route("/schedule/run", methods=["POST"])
def run_schedule():
    body = request.get_json()
    algorithm = body.get('algorithm')
    quantum = body.get('quantum', 2)
    # load tasks from db (current)
    tasks = DB.child('tasks').get()
    task_list = []
    if tasks:
        for k, v in tasks.items():
            task_list.append({
                'id': v.get('id', k),
                'arrival': float(v['arrival']),
                'burst': float(v['burst'])
            })
    if algorithm == 'fcfs':
        res = fcfs.schedule(task_list)
    elif algorithm == 'sjf':
        res = sjf.schedule(task_list)
    elif algorithm == 'rr':
        res = rr.schedule(task_list, quantum=quantum)
    elif algorithm == 'hrrn':
        res = hrrn.schedule(task_list)
    else:
        return jsonify({'error': 'unknown algorithm'}), 400
    # store result
    DB.child('results').push({
        'algorithm': algorithm,
        'quantum': quantum,
        'result': res
    })
    return jsonify(res)

@app.route("/schedule/latest", methods=["GET"])
def latest_result():
    results = DB.child('results').get()
    if not results:
        return jsonify({})
    # results is dict; get last inserted by key order (not guaranteed ordered) — we will pick the last one
    last_key = list(results.keys())[-1]
    return jsonify(results[last_key])

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
