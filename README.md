# DocBox 書源

DocBox 不內建書源。複製下方訂閱網址，在「書庫 → ＋ → 新增書源」貼上，點「匯入書源」。也可以下載 JSON，選「從檔案匯入」。

## 訂閱網址

**完整訂閱**　共 32 條不重複規則，含漫畫、試閱、OPDS 和需登入的 Z-Library。使用 DocBox Android 2.4.5-test.13 或更新版本。

```text
https://raw.githubusercontent.com/yuzlyn/book-source/main/all.json
```

**免登入下載包**　含好讀 8 個分類、Standard Ebooks、Project Gutenberg 全站與中文目錄、4 條漫畫規則。共 15 條，無需輸入帳密。

```text
https://raw.githubusercontent.com/yuzlyn/book-source/main/DocBox-downloads.json
```

其他包可長按連結複製網址。多包之間有重複，匯入相同識別值會更新規則並保留停用狀態。從網址匯入後，可在「設定 → 書庫 → 管理書源」選擇書源並手動更新訂閱。

| 規則 | 用途 |
| --- | --- |
| [DocBox-downloads.json](https://raw.githubusercontent.com/yuzlyn/book-source/main/DocBox-downloads.json) | 電子書與漫畫下載，15 條 |
| [DocBox-zh-comics.json](https://raw.githubusercontent.com/yuzlyn/book-source/main/DocBox-zh-comics.json) | 中文書與中英文漫畫，11 條 |
| [DocBox-sci-fi-manga.json](https://raw.githubusercontent.com/yuzlyn/book-source/main/DocBox-sci-fi-manga.json) | 科幻試閱、作者目錄與官方漫畫，6 條 |
| [standard-ebooks.json](https://raw.githubusercontent.com/yuzlyn/book-source/main/standard-ebooks.json) | 英文章回閱讀，1 條 |
| [xkcd.json](https://raw.githubusercontent.com/yuzlyn/book-source/main/xkcd.json) | 英文漫畫，1 條 |
| [opds.json](https://raw.githubusercontent.com/yuzlyn/book-source/main/opds.json) | 有分頁的 OPDS 搜尋，需 2.4.5-test.13 或更新版本，1 條 |

## 試搜與下載

好讀在測試時無須登入，已能以訪客身分搜尋並下載《沙丘》和《基地系列》三冊。各站可能更新內容或限制存取。請依站點條款與作品授權使用。

| 來源 | 試搜 | 取得方式 |
| --- | --- | --- |
| 好讀 · 奇幻小說 | 沙丘、基地系列、阿西莫夫、艾西莫夫 | 選「下載」或點選分冊名稱，匯入 EPUB |
| 好讀 · 小說園地、世紀百強 | 西遊記、吶喊 | EPUB，部分作品只有章節 |
| 好讀 · 歷史煙雲、武俠小說、懸疑小說、言情小說、隨身智囊 | 上海、射鵰、掠殺、畫夢紀、屠格涅夫 | 有 EPUB 時優先提供檔案，否則依網站提供的線上目錄讀取與下載章節 |
| Standard Ebooks、Project Gutenberg | Alice、Asimov、西遊記 | EPUB |
| xkcd 繁中、Pepper&Carrot 中英版、Pokémon UNITE | 2976、小辣椒、Pepper、寶可夢 | 下載單話或整部漫畫，供 DocBox 離線閱讀 |

搜尋「基地」時，若同時有舊版試閱來源，請選「好讀 · 奇幻小說」的《基地系列》。書庫檔案可在離線時開啟。書源包不含書籍，站點內容和可用地區可能改變。

## 需要登入的書源

「管理書源」會標示「需登入」或「可選擇登入」。點選書源 → 登入，核對 HTTPS 網域後再輸入帳密。請勿將帳號、密碼或 Cookie 寫入規則或傳到 GitHub。

完整訂閱已包含 [Z-Library 實驗性規則](zlibrary.template.json)。在 DocBox Android 2.4.5-test.14 起，進入「設定 → 書庫 → 管理書源 → Z-Library → 登入」，核對頁面上方的站點後即可輸入帳密。預設站點取自 [Z-Library 公開資料](https://mastodon.social/@Z_Lib_official)，點網址卡片可以更改。請先自行確認網域可信。登入狀態只保留在記憶體。

`zlibrary.invalid` 是穩定的識別值。以網址匯入舊規則的使用者，第一次點登入時會從原訂閱讀取預設站點。已設定的網址會保留。若先前從檔案或貼上 JSON 匯入，請重新匯入新版規則。2.4.5-test.13 仍需手動填站點。

只支援靜態結果與回傳登入 Cookie 的表單。若網站要求瀏覽器驗證，App 內的表單可能無法登入。未以真實帳號驗證。

## 中文與漫畫

下載 [DocBox-zh-comics.json](DocBox-zh-comics.json)，在「書庫 → ＋ → 新增書源 → 從檔案匯入」選取檔案。這份規則包含 6 個中文書源和 5 個漫畫書源。若已匯入舊版 Pepper&Carrot 中文源，會更新原規則並保留啟用狀態。舊的 CText 項目可在「設定 → 書庫 → 管理書源」停用，避免每次搜尋都出現 HTTP 403。

輸入下表的書名或關鍵字後點「搜尋線上書源」。此包只搜尋各規則指定的目錄，範圍不含站內所有作品。自 `2.4.5-test.11` 起，靜態目錄會以內建字形表比對繁簡寫法，支援《書名號》。原始書名、正文和送往遠端搜尋服務的關鍵字均保留原文。

| 來源 | 試搜關鍵字 | 內容 |
| --- | --- | --- |
| 古詩集、國學夢 | 西遊記、红楼梦、三國演義 | 簡體古籍與小說 |
| 古文島 | 論語 | 簡體古籍 |
| 維基文庫 · 章回小說 | 西游记、紅樓夢、三國演義、封神演義、鏡花緣、儒林外史 | 六部繁體章回小說 |
| 維基文庫 · 魯迅 | 吶喊、彷徨、朝花夕拾、故事新編 | 四部作品集，〈狂人日記〉收在《吶喊》 |
| Project Gutenberg · 中文 EPUB | 西遊記 | 中文目錄，可下載 EPUB |
| xkcd · 繁體中文 | 時間旅人、2976 | 依單篇標題或編號搜尋 |
| Pepper&Carrot | 小辣椒、蘿蔔 | 《小辣椒与萝卜头》簡體中文版 |
| MiniFantasyTheater、Sandra and Woo、Gaia | 迷你、Sandra、Gaia | 三部英文漫畫，請分別搜尋 |

## 舊版試閱包與官方漫畫

匯入 [DocBox-sci-fi-manga.json](DocBox-sci-fi-manga.json) 後，輸入關鍵字並點「搜尋線上書源」。[官方閱讀連結](DocBox-reading-links.html) 可用瀏覽器打開，收錄《哆啦A夢》《航海王》等跨平台入口，商店版可能需要購買或受地區限制。

| 關鍵字 | 可讀範圍 |
| --- | --- |
| 沙丘、基地 | 三民的六部曲與七部曲繁中試閱，豆瓣閱讀另提供簡中試讀。下載僅含公開書摘。 |
| 阿西莫夫、艾西莫夫、赫伯特 | 古騰堡作者目錄的英文 EPUB，包括 *Youth*、*Operation Haystack*。不含《基地》和《沙丘》全文。 |
| 寶可夢 | 官方《寶可夢大集結》英文漫畫四話，可下載到 DocBox 離線閱讀。 |

豆瓣閱讀規則參考 [aoaostar/legado](https://github.com/aoaostar/legado) 的搜尋入口，改用 DocBox 的 JSON 路徑和靜態網頁選擇器。會將原關鍵字傳至豆瓣，僅取前十筆。套裝取第一個可試讀分冊，部分書目沒有公開正文。其餘五條規則在裝置上比對作品目錄。此包不含腳本。

## 維護訂閱

修改分包 JSON 後執行 `python3 build.py`，將產生的 `all.json` 與分包一同提交。組合時依完整識別網址去重，同站不同 `#` 分類各自保留。
