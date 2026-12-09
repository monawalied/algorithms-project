def toggle(i: int, state: list[bool], toggles: list[int]) -> None:
    state[i] = not state[i]
    toggles.append(i + 1)                 # 1-indexed switch number
    print("Switches:", state)


def set_block(start: int, target: bool, state: list[bool], toggles: list[int]) -> None:
    """Make switches start..n-1 all equal to `target` (they currently all hold `not target`)."""
    n = len(state)
    if start >= n or start <0:                       # base case 1 : out of order index
        return
    if start == n - 1:                    # base case 2: the last switch ,just toggle it
        toggle(start, state, toggles)
        return

    if not target:                        
        set_block(start + 2, False, state, toggles)   # clear everything after start+1
        toggle(start, state, toggles)                 # now `start` may toggle
        set_block(start + 2, True, state, toggles)    # everything after start+1 back ON
        set_block(start + 1, False, state, toggles)   # turn off the rest
    else:                                 # mirror image
        set_block(start + 1, True, state, toggles)
        set_block(start + 2, False, state, toggles)
        toggle(start, state, toggles)
        set_block(start + 2, True, state, toggles)


if __name__ == "__main__":
    n=int(input("Enter number of switches: "))
    if n > 0:
        state, toggles = [True] * n, []
        set_block(0, False, state, toggles)
        print(f"Number of toggles: {len(toggles)}")
        print(f"Toggles sequence: {toggles}")