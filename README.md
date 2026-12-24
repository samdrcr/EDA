# 影片清單 EDA 互動儀表板
# Video List EDA Interactive Dashboard

**作者 Author：范權榮**
**學號 Student ID：111210557**

以 1,017 支影片的清單資料進行探索性資料分析（EDA），並做成可篩選、可排序的雙語（繁體中文／English）互動儀表板與簡報。

Exploratory data analysis (EDA) of a list of 1,017 videos, presented as a filterable, sortable bilingual (Traditional Chinese / English) interactive dashboard and slide deck.

- 線上儀表板 Live dashboard: https://muse.ai/s/ying-pian-qing-dan-eda-hu-69a3abce-xjn7cjxjxaxqxmxsj/loDuJlqyyF5U313AlR2g7dL1_NlQ2RK_UdUkx-xNOmA
- 本機開啟 Open locally: `dashboard/index.html`（單一檔案，含全部資料與繁中／English 切換 / single file with all data and a 繁體中文 / English toggle）

## 資料概況 Dataset at a glance

| 項目 Item | 數值 Value |
|---|---|
| 影片數 Videos | 1,017 |
| 欄位 Columns | 11（video_id, title, publish_date, duration_sec, views, likes, comments, views_per_day, engagement_rate, is_views_outlier_iqr, url） |
| 發布日期 Published | 2017-05-27 – 2026-12-15（另 1 支缺日期 / plus 1 missing date） |
| 總觀看 Total views | 42,772,247 |
| 觀看中位數 Median views | 25,484（平均 mean 42,057） |
| 最高觀看 Top video | 852,927 |

## 主要發現 Key findings

1. **觀看高度集中 Views are concentrated** — 前 100 支影片占總觀看 43.8%，分布明顯右偏，因此以中位數為主。The top 100 videos account for 43.8% of all views; the distribution is strongly right-skewed, so medians are used throughout.
2. **開箱是最大主題 Unboxing dominates** — 標題含「開箱」391 支（38.4%）；觀看中位數較高的是 Windows／電腦、便宜／免費／省錢與遊戲。391 titles (38.4%) contain 「開箱」 (unboxing); Windows/PC, cheap/free and gaming have higher median views.
3. **「實測」拉觀看、「教學」拉互動 Tests pull views, tutorials pull engagement** — 2025 年起，標題含「實測」的觀看中位數高約 31%，互動率卻較低；教學／方法類互動率中位數 2.04% 對 0.79%。Since 2025, 「實測」 (hands-on test) titles have ~31% higher median views but lower engagement, while tutorial/how-to titles reach 2.04% median engagement vs 0.79%.
4. **AI 優勢多為年代混雜 The AI advantage is mostly era confounding** — AI 影片（標題關鍵字判定）130 支，全期觀看中位數高 28%，但只看 2025 年起僅差約 2%（33,175 對 32,578）；較穩健的差異是 AI 影片明顯較長（時長中位數 1,016 對 608 秒）。130 videos are classified AI by title keywords; their +28% all-period median-view gap shrinks to ~2% since 2025 (33,175 vs 32,578), while AI videos are clearly longer (median 1,016s vs 608s).
5. **時長與表現有關 Length matters, with caveats** — 15–30 分鐘影片觀看中位數最高（35,369），但時長與年代、主題混雜，不能直接推論因果。15–30 minute videos peak at a 35,369 median, but length is confounded with era and topic.

## 資料品質 Data quality

- 無重複 `video_id`／標題／網址；缺漏：發布日期 1、按讚 17、留言 29、每日觀看 1、互動率 42。No duplicate IDs/titles/URLs; missing values: date 1, likes 17, comments 29, views/day 1, engagement 42.
- 處理方式：不補值、不刪列；76 支 IQR 觀看異常值保留（真實熱門影片）；各指標以可用樣本計算。Handling: no imputation, no rows deleted; 76 IQR view outliers kept as real hits; each metric uses its available sample.
- `engagement_rate = (likes + comments) / views`，與重算差異僅四捨五入。Verified against recomputation within rounding.

## AI 判斷方式 AI classification

只看標題、大小寫不敏感：出現獨立字詞 `AI`，或 OpenAI、AIGC、大模型、人工智慧、人工智能、生成式、ChatGPT、獨立 `GPT`、Gemini、Claude、Copilot、Midjourney、Stable Diffusion、獨立 `Sora`、機器學習、深度學習、神經網路、大型語言模型、獨立 `LLM`、影像／圖像／文字／語音生成，即歸為 AI；其餘為非 AI。

Title only, case-insensitive: a standalone `AI`, or OpenAI, AIGC, 大模型， 人工智慧， 人工智能， 生成式， ChatGPT, standalone `GPT`, Gemini, Claude, Copilot, Midjourney, Stable Diffusion, standalone `Sora`, 機器學習， 深度學習， 神經網路， 大型語言模型， standalone `LLM`, or 影像/圖像/文字/語音生成. Everything else is non-AI. Content about AI that is not named in the title (e.g. FSD, NVIDIA) therefore counts as non-AI.

## 專案結構 Repository structure

```
.
├── README.md
├── data/
│   └── ada-videos-eda-filtered.csv     # 原始資料 Raw dataset
├── dashboard/
│   └── index.html                      # 雙語互動儀表板（單一檔案）Bilingual dashboard (single file)
├── analysis/
│   ├── eda_analysis.py                 # 可重現分析腳本 Reproducible analysis
│   └── outputs/summary.json            # 分析結果摘要 Summary output
├── docs/
│   └── findings.md                     # 發現與限制 Findings & limitations
└── presentation/
    └── README.md                       # 簡報大綱 Slide deck outline
```

## 重現分析 Reproduce the analysis

```bash
pip install -r requirements.txt
python analysis/eda_analysis.py
```

## 資料限制 Limitations

資料沒有曝光、點閱率、訂閱變化、觀看時長、收益或受眾欄位，無法判斷流量來源與因果；主題與 AI 分類只看標題；累積觀看偏向舊影片、`views_per_day` 偏向新影片，跨年代比較須謹慎。

The dataset has no impressions, CTR, subscriber change, watch time, revenue or audience fields, so traffic sources and causality cannot be judged; topic and AI labels come from titles only; cumulative views favour older videos while `views_per_day` favours newer ones, so cross-era comparisons need care.
