# 主要發現與資料限制 Findings & Limitations

## 發現 Findings

1. **觀看集中且右偏 Concentrated, right-skewed views**
   總觀看 42,772,247，中位數 25,484、平均 42,057；前 10 支占 13.7%、前 100 支占 43.8%（Gini 約 0.57）。
   Total views 42,772,247; median 25,484, mean 42,057; top 10 = 13.7%, top 100 = 43.8% (Gini ≈ 0.57).

2. **熱門影片 Top videos**
   iPhone 16 Pro Max 開箱（852,927）、透視望遠鏡實測（793,009）、KURO K 歌 AI 音響（723,963）、Chrome OS Flex 教學（670,577）、真人尺寸蒂法公仔（603,479）。
   iPhone 16 Pro Max unboxing (852,927), "x-ray telescope" test (793,009), KURO AI karaoke speaker (723,963), Chrome OS Flex tutorial (670,577), life-size Tifa figure (603,479).

3. **主題 Topics（標題關鍵字、可重疊 / title keywords, overlapping）**
   開箱 391 支（38.4%，觀看中位數 28,253）；Windows／電腦 102 支（37,267）；便宜／免費／省錢 51 支（35,968）；遊戲 42 支（33,049）；教學／方法 137 支（29,451，互動率中位數 1.42% 高於整體 0.88%）；玩具／公仔／模型中位數僅 9,491 但平均 54,962，靠少數爆款。
   Unboxing 391 (38.4%, median 28,253); Windows/PC 102 (37,267); cheap/free 51 (35,968); gaming 42 (33,049); tutorial/how-to 137 (29,451, median engagement 1.42% vs 0.88% overall); toys/figures median only 9,491 but mean 54,962 — hit-driven.

4. **標題訊號 Title signals（2025 年起，194 支 / since 2025, 194 videos）**
   「實測」35 支：觀看中位數 41,305 對 31,476（+31%，2025、2026 分開看皆成立），互動率 0.68% 對 1.08%。
   教學／方法 27 支：互動率 2.04% 對 0.79%，觀看中位數 +21%。
   建議：結合實測過程與可照做的方法。此為相關性、非因果。
   「實測」 (hands-on test), 35 videos: median views 41,305 vs 31,476 (+31%, holds in 2025 and 2026 separately), engagement 0.68% vs 1.08%.
   Tutorial/how-to, 27 videos: engagement 2.04% vs 0.79%, median views +21%.
   Recommendation: combine a watchable test with a copyable method. Correlation, not causation.

5. **趨勢與時長 Trend & duration**
   發布量 2020 年最高（182 支）；觀看中位數由 2019 年 12,693 升至 2026 年 34,775，但受影片年齡影響。
   時長中位數 515 秒；15–30 分鐘觀看中位數最高（35,369），5 分鐘以下約 7,236–12,047。
   Output peaked in 2020 (182 videos); median views rose from 12,693 (2019) to 34,775 (2026), affected by video age.
   Median duration 515s; 15–30 min videos peak at 35,369 median views, under 5 min only ~7,236–12,047.

6. **數值關係 Relationships（Spearman）**
   views–views_per_day 0.82；likes–comments 0.84；views–likes 0.71；views–comments 0.60；duration–views 0.27；views–engagement_rate −0.26（觸及越大、互動率越低）。

7. **AI 對非 AI AI vs non-AI**
   AI 130 支（12.8%，占總觀看 13.3%）對非 AI 887 支。全期中位數：觀看 31,016 對 24,277（+28%）、每日觀看 51.0 對 14.7、互動率 0.97% 對 0.85%、時長 827 對 487 秒。
   但 AI 占比由 2022 年 4.5% 升至 2026 年 42.9%；2023 年起觀看僅 +11%（p≈0.54），2025 年起僅 +2%（33,175 對 32,578，p≈0.98），每日觀看 +7%（p≈0.45），時長仍 1,016 對 608 秒。
   結論：沒有證據顯示 AI 標籤本身帶來觀看；穩健差異是 AI 影片較長。
   AI 130 (12.8%, 13.3% of views) vs non-AI 887. All-period medians: views 31,016 vs 24,277 (+28%), views/day 51.0 vs 14.7, engagement 0.97% vs 0.85%, duration 827s vs 487s.
   But AI share rose from 4.5% (2022) to 42.9% (2026); since 2023 views are only +11% (p≈0.54), since 2025 only +2% (33,175 vs 32,578, p≈0.98), views/day +7% (p≈0.45), duration still 1,016s vs 608s.
   Conclusion: no evidence the AI label itself drives views; the robust difference is length.

## 資料品質與處理 Data quality & handling

- 1,017 列、11 欄；`video_id`／標題／網址無重複，無完整重複列。
- 缺漏：publish_date 1、likes 17、comments 29、views_per_day 1、engagement_rate 42（恰等於 likes 或 comments 任一缺漏）。
- 數值欄無負值；views IQR 上界 98,672，76 支異常值與重算一致。
- 處理：不補值、不刪列、不刪異常值；中位數為主、平均為輔；日期趨勢排除缺日期 1 支。
- 1,017 rows, 11 columns; no duplicate IDs/titles/URLs or full rows.
- Missing: publish_date 1, likes 17, comments 29, views_per_day 1, engagement_rate 42 (exactly likes-or-comments missing).
- No negative values; views IQR upper fence 98,672, 76 outliers verified.
- Handling: no imputation, no deletions, outliers kept; medians first; date trends exclude the 1 undated video.

## 限制 Limitations

- 無曝光、點閱率、訂閱變化、觀看時長、收益、受眾欄位 → 無法判斷流量來源與因果。
- 主題與 AI 分類只看標題 → 內容談 AI 但標題未寫者歸非 AI；標題寫 AI 也可能只是產品功能。
- 單一時間快照；累積觀看偏向舊片、`views_per_day` 偏向新片，且小數值四捨五入對老片影響大。
- No impressions/CTR/subscribers/watch time/revenue/audience → no traffic-source or causal claims.
- Topic and AI labels are title-only → AI content unnamed in the title counts as non-AI; "AI" in a title may be just a product feature.
- Single snapshot; cumulative views favour old videos, `views_per_day` favours new ones, and rounding noise is large for tiny old videos.

## 下一步 Next steps

- 加入 YouTube Analytics 匯出（曝光、點閱率、平均觀看時長、流量來源、訂閱增減）。
- 以固定影片年齡做 cohort 比較（如發布後 7／30 天觀看）。
- 實測「實測＋教學」組合格式。
- Add a YouTube Analytics export (impressions, CTR, average view duration, traffic source, subscribers gained).
- Cohort analysis at fixed video age (e.g. views at 7/30 days).
- Test the combined test + tutorial format.
