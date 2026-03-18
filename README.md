# 🦊 Jorgelig Labs Skills

> Reusable AI skills for OpenClaw and other AI agents

## 📦 Available Skills

| Skill | Description | Platform |
|-------|-------------|----------|
| [content-calendar-master](skills/content-calendar-master/) | 30-day social media content calendar generator | Agnostic (Claude, GPT, Gemini, CLI, Next.js, Lambda) |

## 🚀 Quick Start

### Clone this repo
```bash
git clone https://github.com/Jorgelig/jorgelig-labs-skills.git
cd jorgelig-labs-skills
```

### Use a skill
See each skill's README for specific instructions.

## 📁 Repository Structure

```
jorgelig-labs-skills/
├── .gitignore              # Excludes secrets, keys, credentials
├── README.md
├── LICENSE
└── skills/
    └── skill-name/
        ├── SKILL.md        # Main skill definition
        ├── scripts/        # Helper scripts (Python, JS, etc.)
        ├── templates/      # Reusable templates
        └── README.md       # Skill-specific documentation
```

## ⚠️ Security

- **NEVER** commit secrets, API keys, passwords, or credentials
- Use `.gitignore` to exclude sensitive files
- All secrets should be in environment variables
- Review `.gitignore` before committing

## 🤝 Contributing

1. Fork this repo
2. Create a new skill folder under `skills/`
3. Include clear documentation
4. Submit a PR

## 📜 License

MIT License - See LICENSE file
