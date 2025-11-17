## Playwright MonkeyType 自動打字機

這是一個使用 Python 的 [Playwright](https://playwright.dev/) 庫編寫的腳本，旨在自動化執行 [monkeytype.com](https://monkeytype.com/) 網站上的打字測試。

### 主要功能

* 啟動 Chromium 瀏覽器並保持可見模式 (`headless=False`)。
* 導航至 monkeytype.com。
* 處理並拒絕非必要的 Cookie 提示。
* 等待打字練習的單字列表載入。
* **自動讀取**當前活動（`class = active word`）的單字。
* **自動模擬鍵盤輸入**，將讀取的單字及其後的空格輸入到網站。
* 直到無法找到單字（即測試結束）為止，腳本會持續進行打字，然後自動關閉瀏覽器。

### 安裝與運行

#### 1. 安裝 Playwright

您需要安裝 Playwright Python 庫，並設置瀏覽器驅動：

```bash
pip install playwright
playwright install
```

#### 2. 運行腳本

將您的程式碼儲存為一個 Python 文件（例如 `auto_typer.py`），然後在終端機中運行：

```bash
python auto_typer.py
```

### 補充

不知道要怎麼寫可以參考官方文檔[Playwright](https://playwright.dev/docs/intro)，或是使用Playwright官方推薦的工具[Playwright Inspector](https://playwright.dev/docs/debug#playwright-inspector)使用方法如下:

#### 1. 在終端機(Terminal)輸入以下指令並按下Enter

這會同時打開兩個視窗一個是您指定的網頁(Chromium)，另一個是 Playwright Inspector 視窗。

```bash
playwright codegen "web_url"
```

#### 2.​操作瀏覽器視窗​：

* **將滑鼠「懸停」** 在您感興趣的任何元素上（例如:按鈕、連結等）。
* 您會看到網頁的視窗中會**即時顯示**它推薦的定位器。
* 當然也可以直接進行滑鼠或是鍵盤互動，都會直接轉成pycode顯示在Playwright Inspector 視窗。
