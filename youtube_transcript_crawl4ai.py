import asyncio
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode

async def get_youtube_transcript(video_url: str):
    # 1. Define the JavaScript to open the transcript panel
    # We first click 'More' in the description, then 'Show transcript'
    js_interaction = """
    (async () => {
        // 1. Click the 'More' button in the description to reveal 'Show transcript'
        const moreButton = document.querySelector('tp-yt-paper-button#expand') || 
                           document.querySelector('button[aria-label*="More"]');
        if (moreButton) moreButton.click();
        
        await new Promise(r => setTimeout(r, 2000)); // Wait for description to expand

        // 2. Click the 'Show transcript' button
        const transcriptButton = Array.from(document.querySelectorAll('button'))
                                    .find(b => b.textContent.includes('Show transcript'));
        if (transcriptButton) {
            transcriptButton.click();
        } else {
            console.log("Transcript button not found via text, trying selector...");
            const altBtn = document.querySelector('button[aria-label="Show transcript"]');
            if (altBtn) altBtn.click();
        }

        // Wait for transcript to load
        await new Promise(r => setTimeout(r, 3000));
    })();
    """

    # 2. Configure the crawler to wait for the transcript segments to appear
    # Common 2026 selectors: ytd-transcript-segment-list-renderer or .segment-text
    run_config = CrawlerRunConfig(
        js_code=js_interaction,
        wait_for="body",  # Wait for page body to load
        css_selector="ytwTranscriptSegmentViewModelTimestamp", # Extract ONLY the transcript
        flatten_shadow_dom=True,
        cache_mode=CacheMode.BYPASS,
        process_iframes=True,
        page_timeout=120000,  # Increase timeout to 2 minutes
    )

    async with AsyncWebCrawler(config=BrowserConfig(headless=True)) as crawler:
        result = await crawler.arun(url=video_url, config=run_config)

        if result.success:
            print("--- Transcript Extracted ---")
            print(result.markdown)
        else:
            print(f"Failed to extract transcript: {result.error_message}")

if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=k5xF2QVTyCA" # Replace with your video
    asyncio.run(get_youtube_transcript(url))