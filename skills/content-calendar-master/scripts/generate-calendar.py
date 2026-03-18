#!/usr/bin/env python3
"""
Content Calendar Master - Generador de Calendario de Contenidos 30 días
Agnóstico: funciona standalone o como library en cualquier proyecto (Next.js, React, Lambda)
"""

import argparse
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional


# ============================================
# CONTENT PILLARS
# ============================================
CONTENT_PILLARS = {
    "educational": {
        "name": "Educational",
        "description": "Enseña a tu audiencia algo valioso",
        "formats": ["How-to", "Quick tip", "Myth-busting", "Framework", "Tool recommendation"],
        "weight": 0.40
    },
    "behind_the_scenes": {
        "name": "Behind the Scenes",
        "description": "Muestra el proceso real",
        "formats": ["Day in the life", "Process walkthrough", "Lesson learned", "Team"],
        "weight": 0.20
    },
    "social_proof": {
        "name": "Social Proof",
        "description": "Muestra resultados y credibilidad",
        "formats": ["Case study", "Testimonial", "Before/after", "Milestone"],
        "weight": 0.15
    },
    "engagement": {
        "name": "Engagement",
        "description": "Inicia conversaciones y construye comunidad",
        "formats": ["Hot take", "Question", "Poll", "This or that"],
        "weight": 0.15
    },
    "promotional": {
        "name": "Promotional",
        "description": "Promoción directa (usar con moderación)",
        "formats": ["Product demo", "Feature highlight", "Special offer"],
        "weight": 0.10
    }
}

# ============================================
# PLATFORM CONFIGURATION
# ============================================
PLATFORMS = {
    "linkedin": {
        "name": "LinkedIn",
        "best_for": "B2B, SaaS, Agencies",
        "frequency": "3-5x/week",
        "best_times": "Tue-Thu 8-10am, 12pm",
        "content_types": ["text", "carousel", "video", "poll"]
    },
    "twitter": {
        "name": "Twitter/X",
        "best_for": "Tech, Media, Creators",
        "frequency": "1-3x/day",
        "best_times": "9am, 12pm, 5pm",
        "content_types": ["text", "thread", "image", "poll"]
    },
    "instagram": {
        "name": "Instagram",
        "best_for": "E-commerce, Lifestyle",
        "frequency": "4-7x/week",
        "best_times": "11am-1pm, 7-9pm",
        "content_types": ["carousel", "reel", "story", "image"]
    },
    "tiktok": {
        "name": "TikTok",
        "best_for": "Consumer, Education",
        "frequency": "1-3x/day",
        "best_times": "7-9am, 12-3pm, 7-11pm",
        "content_types": ["video", "stitch", "duet"]
    },
    "youtube": {
        "name": "YouTube",
        "best_for": "Education, Demos",
        "frequency": "1-2x/week",
        "best_times": "Thu-Sat 2-4pm",
        "content_types": ["tutorial", "short", "vlog"]
    }
}

# ============================================
# HOOK FORMULAS
# ==========================================
HOOKS = {
    "linkedin": [
        "I {action} and {result}. Here's what I learned:",
        "Most people think {belief}. They're wrong. Here's why:",
        "{number} things I wish I knew before {action}:",
        "Stop {mistake}. Do this instead:"
    ],
    "twitter": [
        "{topic} is broken. Here's how to fix it 🧵",
        "Unpopular opinion: {bold_statement}",
        "{number} things that will {benefit}:",
        "The biggest mistake in {topic}? {mistake}"
    ],
    "instagram": [
        "Save this for later ↓",
        "POV: You finally {desired_outcome}",
        "{number} things about {topic} that will blow your mind",
        "If you're struggling with {problem}, try this →"
    ]
}


def generate_calendar(
    topic: str,
    platforms: List[str] = None,
    days: int = 30,
    brand: str = None
) -> Dict:
    """Generate a 30-day content calendar."""
    
    if platforms is None:
        platforms = ["linkedin", "twitter"]
    
    brand = brand or topic
    start_date = datetime.now()
    
    # Build calendar structure
    calendar = {
        "topic": topic,
        "brand": brand,
        "platforms": platforms,
        "duration_days": days,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": (start_date + timedelta(days=days-1)).strftime("%Y-%m-%d"),
        "pillars": CONTENT_PILLARS,
        "platforms_config": {p: PLATFORMS.get(p, {}) for p in platforms},
        "schedule": []
    }
    
    # Generate daily schedule
    pillar_keys = list(CONTENT_PILLARS.keys())
    
    for day in range(1, days + 1):
        day_schedule = {
            "day": day,
            "posts": []
        }
        
        # Rotate through pillars
        pillar = pillar_keys[(day - 1) % len(pillar_keys)]
        pillar_info = CONTENT_PILLARS[pillar]
        
        for platform in platforms:
            if platform in PLATFORMS:
                post = {
                    "platform": platform,
                    "pillar": pillar,
                    "pillar_weight": pillar_info["weight"],
                    "content_type": PLATFORMS[platform]["content_types"][(day - 1) % len(PLATFORMS[platform]["content_types"])],
                    "suggested_time": PLATFORMS[platform]["best_times"].split(",")[0].strip(),
                    "hook_formula": HOOKS.get(platform, [""])[(day - 1) % len(HOOKS.get(platform, [""]))],
                    "format": pillar_info["formats"][(day - 1) % len(pillar_info["formats"])]
                }
                day_schedule["posts"].append(post)
        
        calendar["schedule"].append(day_schedule)
    
    return calendar


def generate_markdown(calendar: Dict) -> str:
    """Generate Markdown output from calendar."""
    
    md = f"""# 📅 Content Calendar: {calendar['brand']}

**Topic:** {calendar['topic']}
**Period:** {calendar['start_date']} - {calendar['end_date']}
**Platforms:** {', '.join(calendar['platforms'])}

---

## 📊 Content Pillars

| Pillar | Weight | Description |
|--------|--------|-------------|
"""
    
    for key, pillar in calendar['pillars'].items():
        md += f"| {pillar['name']} | {int(pillar['weight']*100)}% | {pillar['description']} |\n"
    
    md += "\n## 📅 30-Day Schedule\n\n"
    
    for day in calendar['schedule']:
        md += f"### Day {day['day']}\n\n"
        
        for post in day['posts']:
            md += f"**{post['platform'].capitalize()}** ({post['content_type']})\n"
            md += f"- Pillar: {post['pillar']}\n"
            md += f"- Format: {post['format']}\n"
            md += f"- Hook: {post['hook_formula']}\n"
            md += f"- Time: {post['suggested_time']}\n\n"
    
    md += f"""

---

## 🎯 Tips by Platform

"""
    
    for platform in calendar['platforms']:
        if platform in PLATFORMS:
            config = PLATFORMS[platform]
            md += f"### {config['name']}\n"
            md += f"- Best for: {config['best_for']}\n"
            md += f"- Frequency: {config['frequency']}\n"
            md += f"- Best times: {config['best_times']}\n\n"
    
    return md


def main():
    parser = argparse.ArgumentParser(description="Content Calendar Generator")
    parser.add_argument("--topic", required=True, help="Topic or niche")
    parser.add_argument("--platforms", default="linkedin,twitter", help="Comma-separated platforms")
    parser.add_argument("--days", type=int, default=30, help="Number of days")
    parser.add_argument("--brand", help="Brand name")
    parser.add_argument("--output", choices=["markdown", "json"], default="markdown", help="Output format")
    parser.add_argument("--file", help="Output file (default: stdout)")
    
    args = parser.parse_args()
    
    platforms = [p.strip() for p in args.platforms.split(",")]
    
    calendar = generate_calendar(
        topic=args.topic,
        platforms=platforms,
        days=args.days,
        brand=args.brand
    )
    
    if args.output == "json":
        output = json.dumps(calendar, indent=2)
    else:
        output = generate_markdown(calendar)
    
    if args.file:
        with open(args.file, 'w') as f:
            f.write(output)
        print(f"Calendar saved to: {args.file}")
    else:
        print(output)


if __name__ == "__main__":
    main()
