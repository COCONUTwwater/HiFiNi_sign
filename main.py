import os
import sys
import requests

def main():
    # 从环境变量获取 cookie
    cookie_str = os.environ.get("HIFINI_COOKIE")
    if not cookie_str:
        print("❌ Error: 环境变量 HIFINI_COOKIE 未设置")
        sys.exit(1)

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/plain, */*; q=0.01',
        'X-Requested-With': 'XMLHttpRequest',
        'Origin': 'https://hifini.net',
        'Referer': 'https://hifini.net/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-origin',
        'Cookie': cookie_str,
    }

    try:
        print("🚀 开始执行 HiFiNi 签到...")
        response = requests.post('https://hifini.net/sg_sign.htm', headers=headers)
        response.raise_for_status()
        
        print(f"📡 状态码: {response.status_code}")
        print(f"📄 响应内容: {response.text}")

        # 根据响应判断结果 (HiFiNi 成功通常返回 "成功" 字样或相关 code)
        # 实际返回可能是纯文本或者 JSON，视具体实现而定，但通常打印出来就知道了
        if "成功" in response.text or "已经" in response.text:
            print("✅ 签到成功 (或已签到)")
        else:
            print("⚠️ 签到结果未知，请检查响应内容")
            
    except Exception as e:
        print(f"❌ 请求发生错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
