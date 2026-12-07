"""
문제 설명
회사원 Demi는 가끔은 야근을 하는데요, 야근을 하면 야근 피로도가 쌓입니다.
야근 피로도는 야근을 시작한 시점에서 남은 일의 작업량을 제곱하여 더한 값입니다.
Demi는 N시간 동안 야근 피로도를 최소화하도록 일할 겁니다.
Demi가 1시간 동안 작업량 1만큼을 처리할 수 있다고 할 때,
퇴근까지 남은 N 시간과 각 일에 대한 작업량 works에 대해 야근 피로도를 최소화한 값을 리턴하는 함수 solution을 완성해주세요.

제한 사항
works는 길이 1 이상, 20,000 이하인 배열입니다.
works의 원소는 50000 이하인 자연수입니다.
n은 1,000,000 이하인 자연수입니다.
"""


def solution(n, works):
    answer = 0
    works.sort(reverse=True)
    max_work = works[0] - 1

    while n > 0:
        for i in range(len(works)):
            if works[i] > max_work:
                n -= 1
                works[i] -= 1
                if n == 0:
                    break
            else:
                break
        max_work -= 1

    if any(w < 0 for w in works):
        return 0

    answer = sum([w**2 for w in works])
    return answer


if __name__ == "__main__":
    solution(4, [4, 3, 3])
    solution(1, [2, 1, 2])
    solution(3, [1, 1])
