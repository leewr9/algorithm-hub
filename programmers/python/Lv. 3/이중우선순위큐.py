
def solution(operations):
    answer = []
    for op in operations:
        if op[0] == "I":
            num = int(op[2:])
            answer.append(num)
        elif op[0] == "D" and answer:
            if op[2:] == "1":
                max_num = max(answer)
                answer.remove(max_num)
            elif op[2:] == "-1":
                min_num = min(answer)
                answer.remove(min_num)
    return [max(answer), min(answer)] if answer else [0, 0]


if __name__ == "__main__":
    solution(["I 16", "I -5643", "D -1", "D 1", "D 1", "I 123", "D -1"])
    solution(["I -45", "I 653", "D 1", "I -642", "I 45", "I 97", "D 1", "D -1", "I 333"])