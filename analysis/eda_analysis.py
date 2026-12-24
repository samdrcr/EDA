"""影片清單 EDA / Video List EDA — reproducible analysis.

Usage:
    python analysis/eda_analysis.py

Reads data/ada-videos-eda-filtered.csv and writes analysis/outputs/summary.json.
Only fields present in the CSV are analysed; topic and AI labels are inferred
from video titles with the explicit keyword rules below.
"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "ada-videos-eda-filtered.csv"
OUT = ROOT / "analysis" / "outputs" / "summary.json"

# AI 判斷方式（只看標題、大小寫不敏感）/ AI classification (title only)
AI_PATTERN = re.compile(
    r"(?<![A-Za-z])AI(?![A-Za-z])|OpenAI|AIGC|大模型|人工智慧|人工智能|生成式|"
    r"ChatGPT|(?<![A-Za-z])GPT(?![A-Za-z])|Gemini|Claude|Copilot|Midjourney|"
    r"Stable\s*Diffusion|(?<![A-Za-z])Sora(?![A-Za-z])|機器學習|深度學習|"
    r"神經網路|大型語言模型|(?<![A-Za-z])LLM(?![A-Za-z])|"
    r"影像生成|圖像生成|文字生成|語音生成",
    re.IGNORECASE,
)

# 主題關鍵字（可重疊、由標題推得）/ Topic keywords (overlapping, from titles)
TOPICS = {
    "開箱 unboxing": r"開箱",
    "評測/實測 review/test": r"評測|實測|測試|體驗|心得",
    "手機 phones": r"手機|iPhone|Android|三星|Samsung|小米|Pixel",
    "教學/方法 tutorial/how-to": r"教學|如何|方法|技巧|攻略|設定|安裝",
    "iPhone/Apple": r"iPhone|Apple|iPad|Mac|AirPods|AirDrop|AirPlay|iOS",
    "Windows/電腦 Windows/PC": r"Windows|電腦|PC|筆電|主機|Chrome OS|作業系統",
    "便宜/免費/省錢 cheap/free": r"便宜|免費|省錢|半價|優惠|折扣|CP值",
    "遊戲 gaming": r"遊戲|Switch|PS5|PlayStation|Xbox|Steam|電玩",
    "相機/攝影/空拍 camera/drone": r"相機|攝影|空拍|鏡頭|GoPro|拍攝",
    "玩具/公仔/模型 toys/figures": r"玩具|公仔|模型|樂高|LEGO|扭蛋|盲盒",
}


def med(s):
    return None if s.dropna().empty else float(s.median())


def main():
    df = pd.read_csv(SRC, encoding="utf-8-sig")
    df["publish_date"] = pd.to_datetime(df["publish_date"], errors="coerce")
    df["year"] = df["publish_date"].dt.year
    df["is_ai"] = df["title"].astype(str).str.contains(AI_PATTERN)

    summary = {
        "shape": {"rows": int(len(df)), "columns": list(df.columns)},
        "date_range": {
            "min": str(df["publish_date"].min().date()),
            "max": str(df["publish_date"].max().date()),
            "missing": int(df["publish_date"].isna().sum()),
        },
        "missing": {c: int(df[c].isna().sum()) for c in df.columns},
        "duplicates": {
            "full_rows": int(df.duplicated().sum()),
            "video_id": int(df.duplicated("video_id").sum()),
            "title": int(df.duplicated("title").sum()),
            "url": int(df.duplicated("url").sum()),
        },
        "views": {
            "total": int(df["views"].sum()),
            "median": med(df["views"]),
            "mean": float(df["views"].mean()),
            "p25": float(df["views"].quantile(0.25)),
            "p75": float(df["views"].quantile(0.75)),
            "p90": float(df["views"].quantile(0.90)),
            "max": int(df["views"].max()),
            "top10_share": float(df.nlargest(10, "views")["views"].sum() / df["views"].sum()),
            "top100_share": float(df.nlargest(100, "views")["views"].sum() / df["views"].sum()),
            "iqr_outliers": int(df["is_views_outlier_iqr"].sum()),
        },
        "top_videos": df.nlargest(10, "views")[
            ["video_id", "title", "publish_date", "views", "likes", "comments", "url"]
        ].assign(publish_date=lambda d: d["publish_date"].dt.date.astype(str)).to_dict("records"),
        "by_year": (
            df.groupby("year")
            .agg(n=("views", "size"), views_median=("views", "median"),
                 views_per_day_median=("views_per_day", "median"),
                 engagement_median=("engagement_rate", "median"),
                 ai_share=("is_ai", "mean"))
            .reset_index()
            .to_dict("records")
        ),
        "topics": {},
        "correlations_spearman": df[
            ["duration_sec", "views", "likes", "comments", "views_per_day", "engagement_rate"]
        ].corr(method="spearman").round(3).to_dict(),
        "ai_vs_non_ai": {},
        "title_signals_2025_onward": {},
    }

    for name, pattern in TOPICS.items():
        mask = df["title"].astype(str).str.contains(pattern, case=False, regex=True)
        summary["topics"][name] = {
            "n": int(mask.sum()),
            "views_median": med(df.loc[mask, "views"]),
            "engagement_median": med(df.loc[mask, "engagement_rate"]),
        }

    for label, sub in [("all", df), ("2023_onward", df[df["year"] >= 2023]),
                       ("2025_onward", df[df["year"] >= 2025])]:
        entry = {}
        for group, mask in [("ai", sub["is_ai"]), ("non_ai", ~sub["is_ai"])]:
            g = sub[mask]
            entry[group] = {
                "n": int(len(g)),
                "views_median": med(g["views"]),
                "views_per_day_median": med(g["views_per_day"]),
                "engagement_median": med(g["engagement_rate"]),
                "duration_median_sec": med(g["duration_sec"]),
            }
        summary["ai_vs_non_ai"][label] = entry

    recent = df[df["year"] >= 2025]
    for name, pattern in [("實測 hands-on test", r"實測"),
                          ("教學/方法 tutorial/how-to", TOPICS["教學/方法 tutorial/how-to"])]:
        mask = recent["title"].astype(str).str.contains(pattern, regex=True)
        summary["title_signals_2025_onward"][name] = {
            "n": int(mask.sum()),
            "views_median_with": med(recent.loc[mask, "views"]),
            "views_median_without": med(recent.loc[~mask, "views"]),
            "engagement_median_with": med(recent.loc[mask, "engagement_rate"]),
            "engagement_median_without": med(recent.loc[~mask, "engagement_rate"]),
        }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str),
                   encoding="utf-8")
    print(f"Wrote {OUT} ({len(df)} videos, AI={int(df['is_ai'].sum())})")


if __name__ == "__main__":
    main()
