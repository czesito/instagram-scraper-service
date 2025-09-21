# Instagram Scraper Service

獨立的 Instagram 貼文爬蟲 API 服務，從 ShiningPaw 專案中分離出來的微服務。

## 功能特色

- 🚀 FastAPI 框架，高效能 API 服務
- 📸 支援 Instagram 貼文資訊爬取
- 🐳 Docker 容器化部署
- 🔍 健康檢查端點
- 📝 完整的 API 文檔

## 快速開始

### 使用 Docker（推薦）

```bash
# 建構映像
docker build -t instagram-scraper .

# 執行容器
docker run -d -p 8000:8000 --name instagram-scraper instagram-scraper

# 查看日誌
docker logs -f instagram-scraper

# 停止容器
docker stop instagram-scraper

# 移除容器
docker rm instagram-scraper
```

### 本地開發

```bash
# 安裝依賴
pip install -r requirements.txt

# 啟動服務
python app.py
```

## API 使用方式

服務啟動後，可以透過以下端點使用：

### 健康檢查

```bash
curl http://localhost:8000/health
```

### 爬取 Instagram 貼文

```bash
curl -X POST "http://localhost:8000/scrape" \
     -H "Content-Type: application/json" \
     -d '{"post_url": "https://www.instagram.com/p/SHORTCODE/"}'
```

### API 文檔

啟動服務後，可以在以下網址查看完整的 API 文檔：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 回應格式

成功回應：
```json
{
  "success": true,
  "data": {
    "postUrl": "https://www.instagram.com/p/SHORTCODE/",
    "shortcode": "SHORTCODE",
    "imageUrl": "https://...",
    "videoUrl": null,
    "caption": "貼文內容...",
    "postDate": "2023-12-01T12:00:00",
    "isVideo": false,
    "likes": 100,
    "comments": 10,
    "ownerUsername": "username",
    "ownerFullName": "Full Name"
  }
}
```

錯誤回應：
```json
{
  "success": false,
  "error": "錯誤訊息",
  "errorType": "錯誤類型"
}
```

## 環境需求

- Python 3.11+
- Docker（可選）

## 依賴套件

- FastAPI: Web 框架
- Uvicorn: ASGI 伺服器
- Instaloader: Instagram 爬蟲庫
- Pydantic: 資料驗證

## 注意事項

- 請遵守 Instagram 的使用條款和 robots.txt
- 建議適當控制請求頻率，避免被封鎖
- 本服務僅供學習和研究用途
