import random
# 参数
EPSILON = 0.9
MIN_EPSILON = 0.05
GAMMA = 0.8
ALPHA = 0.1
EPISODES = 1000000
TERMINATE = 20
WALLS = [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4) , (2, 5), (3, 3),(4, 5), (7, 7), (7, 8), (7, 9)]
TARGET = (8, 8)
COLUMNS = 10
ROW = 10
MONET_CAROL = "a"
EXPECTED_SARSA = "b"
Q_LEARNING = "c"

# 动作
UP, DOWN, RIGHT, LEFT = 0, 1, 2, 3
ACTIONS = [UP, DOWN, RIGHT, LEFT]

Q = {(x, y): {a: 0 for a in ACTIONS} for x in range(COLUMNS) for y in range(ROW) if (x, y) not in WALLS}

def move(state, actionNext = None):
    x, y = state
    
    if actionNext == None:
        policy = random.random()
        if policy > EPSILON: 
            action = max(Q[state], key=Q[state].get) # type: ignore
        else: 
            action = random.choice(ACTIONS)
    else:
        action = actionNext
    if action == UP: y = max(y-1, 0)
    if action == DOWN: y = min(y+1, ROW-1)
    if action == LEFT: x = max(x-1, 0)
    if action == RIGHT: x = min(x+1, COLUMNS-1)
    if (x, y) in WALLS: x, y = state
    reward = 0 if (x, y) == TARGET else (-2 if (x, y) == state else -1)
    return (action, reward, (x, y))  


def qUpdateMonetCarol(trajectory):
    Gt = 0
    for state, action, reward, _ in reversed(trajectory):
        Gt = reward + Gt * GAMMA
        Q[state][action] += ALPHA * (Gt - Q[state][action])


def qUpdateSARSA(reward, state, action, stateNew):
    policy = random.random()
    if policy > EPSILON:
        actionNext = max(Q[stateNew], key=Q[stateNew].get)
    else:
        actionNext = random.choice(ACTIONS)
    TD = reward + GAMMA * Q[stateNew][actionNext]
    Q[state][action] += ALPHA * (TD - Q[state][action])
    return actionNext


def qUpdateExpectedSARSA(reward, state, action, stateNew):
    TD = reward + GAMMA * (EPSILON * sum(list(Q[stateNew].values())) / 4 + (1 - EPSILON) * max(list(Q[stateNew].values())))
    Q[state][action] += ALPHA * (TD - Q[state][action])


def qUpdateQlearning(reward, state, action, stateNew):
    TD = reward + GAMMA * max(list(Q[stateNew].values()))
    Q[state][action] += ALPHA * (TD - Q[state][action])


def MonetCarol():
    trajectory = []
    state = random.choice(list(Q.keys()))
    for _ in range(TERMINATE):
        if state == TARGET: 
            break
        action, reward, stateNew = move(state)
        trajectory.append((state, action, reward, stateNew))
        if stateNew == TARGET:
            break
        state = stateNew
    qUpdateMonetCarol(trajectory)


def SARSA():
    trajectory = []
    state = random.choice(list(Q.keys()))
    actionNext = None
    for _ in range(TERMINATE):
        if state == TARGET:
            break
        action, reward, stateNew = move(state, actionNext)
        trajectory.append((state, action, reward, stateNew))
        if stateNew == TARGET:
            break
        actionNext = qUpdateSARSA(reward, state, action, stateNew)
        state = stateNew


def ExpectedSARSA():
    trajectory = []
    state = random.choice(list(Q.keys()))
    for _ in range(TERMINATE):
        if state == TARGET:
            break
        action, reward, stateNew = move(state)
        trajectory.append((state, action, reward, stateNew))
        if stateNew == TARGET:
            break
        qUpdateExpectedSARSA(reward, state, action, stateNew)
        state = stateNew


def Qlearning():
    trajectory = []
    state = random.choice(list(Q.keys()))
    for _ in range(TERMINATE):
        if state == TARGET:
            break
        action, reward, stateNew = move(state)
        trajectory.append((state, action, reward, stateNew))
        if stateNew == TARGET:
            break
        qUpdateQlearning(reward, state, action, stateNew)
        state = stateNew


method = input("请选择一个无模型学习方法\na).Monet Carol\nb).SARSA\nc).Expected SARSA\nd).Q Learning\n")


for _ in range(EPISODES):
    if method == "a":
        MonetCarol()
    elif method == "b":
        SARSA()
    elif method == "c":
        ExpectedSARSA()
    elif method == "d":
        Qlearning()
    EPSILON -= (EPSILON - MIN_EPSILON) / EPISODES


for y in range(ROW):
    row = []
    for x in range(COLUMNS):
        if (x, y) in WALLS:
            row.append("X")
        elif (x, y) == TARGET:
            row.append("O")
        else:
            best = max(Q[(x, y)], key=Q[(x, y)].get) # type: ignore
            row.append(["↑", "↓", "→", "←"][best])
    print(" ".join(row))