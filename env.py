from tasks import tasks

current_index = 0

def reset():
    global current_index
    current_index = 0
    return tasks[current_index]

def step(action):
    global current_index

    correct = tasks[current_index]["answer"]

    # reward logic
    if action == correct:
        reward = 1.0
    elif action in ["support", "sales"]:
        reward = 0.5
    else:
        reward = 0.0

    current_index += 1

    done = current_index >= len(tasks)

    if not done:
        next_state = tasks[current_index]
    else:
        next_state = None

    return next_state, reward, done, {}

def state():
    return tasks[current_index]