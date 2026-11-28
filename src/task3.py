def turnOffSwitchesHelper(n: int, state: list[bool], toggles: list[int]) -> tuple[int, list[int]]:
    if n <= 0:
        return 0, []
    count, toggles = turnOffSwitchesHelper(n - 1, state, toggles)
    ensure_state(n - 1, False, state, toggles)
    return len(toggles), toggles

def can_toggle(index: int , n:int , state: list[bool])->bool:
        if index<0 or index>=n:
            return False
        if index==n-1:
            return True
        if not state[index + 1]:
            return False
        for j in range(index + 2, n):
            if state[j]:
                return False
        return True

def ensure_state(index: int, target: bool, state: list[bool], toggles: list[int]) -> None:
    n = len(state)
    if index < 0 or index >= n or state[index] == target:
        return

    # make the right neighbor ON first (this may switch index+2 ON)
    if index < n - 1 and not state[index + 1]:
        ensure_state(index + 1, True, state, toggles)

    # then clear everything beyond it, left to right
    for j in range(index + 2, n):
        if state[j]:
            ensure_state(j, False, state, toggles)

    toggle(index, n, state, toggles)


def toggle(i: int, n: int, state: list[bool], toggles: list[int]) -> None:
        if can_toggle(i, n, state):
            state[i] = not state[i]
            print(f"states: {state}")
            toggles.append(i + 1)  # to provide the sequence of toggles

def turnOffSwitches(n: int) -> tuple[int, list[int]]:
    if n <= 0:
        return 0, []
    if n == 1:
        return 1, [1]
    state = [True] * n 
    toggles = []
    print(f"Initial states: {state}")
    minMovs, toggles = turnOffSwitchesHelper(n, state, toggles)
    return minMovs, toggles

if __name__ == "__main__":
    n = int(input("Enter number of switches: "))
    count, toggles = turnOffSwitches(n) 
    print(f"Number of toggles: {count}")
    print(f"Toggles sequence: {toggles}")

    
    
