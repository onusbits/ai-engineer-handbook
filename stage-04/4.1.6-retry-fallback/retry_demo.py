import random
import time

RETRY_CODES = {429, 500, 503}  # konjam wait pannaa sari aagakoodiyavai


class ApiError(Exception):
    def __init__(self, code):
        self.code = code


# fake API: list-la irukka errors-a oru oru thadava tharum
def make_api(errors):
    def api():
        if errors:
            raise ApiError(errors.pop(0))
        return "OK"
    return api


def call_with_retry(api, tries=3):
    for attempt in range(1, tries + 1):
        try:
            return api()
        except ApiError as e:
            print(f"  try {attempt}: error {e.code}")
            if e.code not in RETRY_CODES or attempt == tries:
                raise  # retry panni payan illa
            # 1s, 2s, 4s ... plus konjam random wait
            time.sleep(2 ** (attempt - 1) + random.random())


def ask(main, backup):
    try:
        return call_with_retry(main)
    except ApiError as e:
        if e.code not in RETRY_CODES:
            raise  # namma request-la thappu: backup-um fail aagum
        print("  fallback: backup model")
        return call_with_retry(backup)


print("Case 1: temporary error")
print(ask(make_api([429]), make_api([])))

print("Case 2: main model down")
print(ask(make_api([503, 503, 503]), make_api([])))

print("Case 3: bad request")
try:
    ask(make_api([400]), make_api([]))
except ApiError as e:
    print("stopped:", e.code)