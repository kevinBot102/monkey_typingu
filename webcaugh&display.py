from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False) #關掉隱藏 預設會在背景運行
    page = browser.new_page()  #開新頁面
    page.goto("https://monkeytype.com/",wait_until="domcontentloaded") 
    #有些網站會有圖片廣告等需要載入，預設的load會等到所有元素載入，非常容易超時raise錯誤，所以建議先載入html框架，再用 wait_for_selector 單獨等元素
    #框架操作
    page.get_by_role("button",name="reject non-essential").click()  #點cookies的button
    #框架操作
    page.wait_for_selector("#words", timeout=30000) #等待id = words 載入 (網頁有使用java script)
    while True:
        try:
            words=page.locator("div.word.active")
            page.keyboard.type(words.inner_text()+" ")
        except Exception as e:
            print("finish")
            browser.close()
            break

#官方錄製用工具 (可以直接轉成pycode)
#playwright codegen "web_url"