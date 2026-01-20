import requests

cookies = {
    "g_state": '{"i_l":0,"i_ll":1763096458535,"i_b":"C5hqQVUKhSMXdBqo2P3MWIDNbIL2qvLR+cHWhfllQsI"}',
    "SESSION_ID": "b2ece8d766d9440fa757649330b1f60a",
}

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:144.0) Gecko/20100101 Firefox/144.0",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.5",
    # 'Accept-Encoding': 'gzip, deflate, br, zstd',
    "X-Client-Type": "web",
    "sentry-trace": "5a113edace51445abaff84860b44dde3-9670f9b50b38483c-0",
    "baggage": "sentry-environment=production,sentry-release=pigeon_production%40v0.1.43,sentry-public_key=5f46138160b2461b9e0fb4bb1cc803bc,sentry-trace_id=9482a0a88a9048cdb99a04e613857ffb,sentry-sample_rate=0.01,sentry-transaction=%2Fjobs%2Frecommend,sentry-sampled=false",
    "Connection": "keep-alive",
    "Referer": "https://jobright.ai/jobs/recommend",
    # 'Cookie': 'g_state={"i_l":0,"i_ll":1763096458535,"i_b":"C5hqQVUKhSMXdBqo2P3MWIDNbIL2qvLR+cHWhfllQsI"}; SESSION_ID=b2ece8d766d9440fa757649330b1f60a',
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    # Requests doesn't support trailers
    # 'TE': 'trailers',
}

params = {
    "refresh": "true",
    "sortCondition": "0",
    "position": "0",
}

response = requests.get(
    "https://jobright.ai/swan/recommend/list/jobs",
    params=params,
    cookies=cookies,
    headers=headers,
)

print(response.json())
