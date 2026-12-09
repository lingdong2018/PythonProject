from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # 1. 启动浏览器
    browser = p.chromium.launch(headless=False)

    # 2. 创建浏览器页面
    page = browser.new_page()

    # 3. 打开网页
    page.goto("https://example.com")

    # 4. 获取网页标题
    title = page.title()

    print("网页标题：", title)

    # 5. 断言判断
    assert title == "Example Domain", "网页标题不正确"

    print("测试结果：PASS")

    # 6. 关闭浏览器
    browser.close()