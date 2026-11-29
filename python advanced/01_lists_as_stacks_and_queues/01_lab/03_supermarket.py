from collections import deque

def empty_queue(q: deque[str]) -> None:
    while q:
        print(q.popleft())

token = input()
people = deque()


while not token == "End":
    if token == "Paid":
        empty_queue(people)
    else:
        people.append(token)

    token = input()

print(f"{len(people)} people remaining.")
