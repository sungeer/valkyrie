import json

import httpx2 as httpx

BASE_URL = 'http://127.0.0.1:8848'


def stream_chat():
    url = f'{BASE_URL}/chat.stream'

    chunks = []

    with httpx.stream('POST', url, json={}, timeout=None, verify=False) as resp:
        for line in resp.iter_lines():
            if not line:
                continue
            data = json.loads(line)
            chunks.append(data['delta'])
            print(data['delta'], end='', flush=True)

    print()

    return ''.join(chunks)


def main():
    data = stream_chat()
    return data


if __name__ == '__main__':
    ret = main()
    print(ret)
