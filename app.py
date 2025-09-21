#!/usr/bin/env python3
"""
Instagram Post Scraper API Service
獨立的 Instagram 貼文爬蟲 API 服務
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
import instaloader
from datetime import datetime
import logging
from typing import Optional

# 設定日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Instagram Scraper API",
    description="獨立的 Instagram 貼文爬蟲服務",
    version="1.0.0"
)

class ScrapeRequest(BaseModel):
    post_url: str

class InstagramPostData(BaseModel):
    postUrl: str
    shortcode: str
    imageUrl: str
    videoUrl: Optional[str] = None
    caption: str
    postDate: str
    isVideo: bool
    likes: int
    comments: int
    ownerUsername: str
    ownerFullName: str

class ScrapeResponse(BaseModel):
    success: bool
    data: Optional[InstagramPostData] = None
    error: Optional[str] = None
    errorType: Optional[str] = None

def scrape_instagram_post(post_url: str) -> ScrapeResponse:
    """
    爬取 Instagram 貼文資訊
    
    Args:
        post_url (str): Instagram 貼文 URL
        
    Returns:
        ScrapeResponse: 包含貼文資訊的回應物件
    """
    try:
        # 創建 Instaloader 實例
        L = instaloader.Instaloader()
        
        # 從 URL 提取 shortcode
        if "/p/" not in post_url:
            raise ValueError("Invalid Instagram post URL")
        
        shortcode = post_url.split("/p/")[1].split("/")[0]
        
        # 獲取 Post 物件
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        
        # 準備要輸出的資料
        post_data = InstagramPostData(
            postUrl=post_url,
            shortcode=post.shortcode,
            imageUrl=post.url,
            videoUrl=post.video_url if post.is_video else None,
            caption=post.caption or "",
            postDate=post.date_utc.isoformat(),
            isVideo=post.is_video,
            likes=post.likes,
            comments=post.comments,
            ownerUsername=post.owner_username,
            ownerFullName=post.owner_profile.full_name if post.owner_profile else "",
        )
        
        return ScrapeResponse(success=True, data=post_data)
        
    except Exception as e:
        logger.error(f"Error scraping Instagram post: {str(e)}")
        return ScrapeResponse(
            success=False,
            error=str(e),
            errorType=type(e).__name__
        )

@app.get("/")
async def root():
    """健康檢查端點"""
    return {"message": "Instagram Scraper API is running", "status": "healthy"}

@app.get("/health")
async def health_check():
    """健康檢查端點"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/scrape", response_model=ScrapeResponse)
async def scrape_post(request: ScrapeRequest):
    """
    爬取 Instagram 貼文
    
    Args:
        request: 包含貼文 URL 的請求物件
        
    Returns:
        ScrapeResponse: 爬取結果
    """
    if not request.post_url:
        raise HTTPException(status_code=400, detail="Post URL is required")
    
    # 驗證 URL 格式
    if not request.post_url.startswith("https://www.instagram.com/p/"):
        raise HTTPException(status_code=400, detail="Invalid Instagram post URL format")
    
    result = scrape_instagram_post(request.post_url)
    
    if not result.success:
        raise HTTPException(
            status_code=500, 
            detail={
                "error": result.error,
                "errorType": result.errorType
            }
        )
    
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
