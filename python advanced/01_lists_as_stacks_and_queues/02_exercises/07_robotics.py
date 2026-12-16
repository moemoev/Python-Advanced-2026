from collections import deque

def transform_time(time: str) -> int:
    vals = [int(el) for el in time.split(":")]

    total_seconds = 3600 * vals[0] + 60 * vals[1] + vals[2]

    return total_seconds

def format_time(seconds: int)-> str:
    seconds = seconds % (24 * 60 * 60)

    hh = seconds // 3600
    mm = (seconds % 3600) // 60
    ss = seconds % 60

    return f"{hh:02d}:{mm:02d}:{ss:02d}"

def check_robots_status(robots: tuple[dict], time: int):
    for r in robots:
        if r["available_at"] <= time:
            r["idle"] = True


def get_first_free_robot(robots: tuple[dict], time: int)-> dict|None:
    for r in robots:
        if r["idle"]:
            r["available_at"] = time + r["processing_time"]
            r["idle"] = False
            return r

    return None

# read robots and time intervals, create tuple with vals (["name": str, work_time: int, time_free_again: int, free: bool])
robots = [el.split("-") for el in input().split(";")]
start_time = transform_time(input())

robots_status = tuple({"name":el[0], "processing_time": int(el[1]), "available_at": start_time, "idle": True} for el in robots)

# read products and append to deque
products = deque()
token = input()

while token != "End":
    products.append(token)
    token = input()

time = start_time

while products:
    time += 1

    check_robots_status(robots_status, time)

    idle_robot = get_first_free_robot(robots_status, time)

    if not idle_robot:
        products.rotate(-1)
        continue

    print(f"{idle_robot['name']} - {products.popleft()} [{format_time(time)}]")