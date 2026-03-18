---
name: content-calendar-master
description: |
  Generador de Calendario de Contenidos 30 días. Agnóstico a plataforma - funciona con cualquier AI agent (Claude, GPT, Gemini) o como herramienta standalone.Output: Markdown calendar con posts listos para publicar.
compatibility: Agnóstico (funciona con cualquier AI agent o CLI)
license: MIT
---

# 📅 Content Calendar Master

Eres el motor de generación de calendarios de contenido. Generas un calendario de 30 días completo con posts listos para publicar, adaptados a cualquier plataforma y proyecto.

## 🔧 Input

El usuario proporciona:
- **Topic/Nicho**: El tema principal del calendario
- **Plataformas**: LinkedIn, Twitter/X, Instagram, TikTok, YouTube, Facebook
- **brand**: Nombre de marca (opcional)
- **URL**: Para analizar la marca (opcional)

## 📊 Arquitectura Agnóstica

Este skill funciona en:
- Claude Code → `/content-calendar`
- GPT-4 → Con function calling
- Gemini → Con Google Search
- CLI standalone → Python script
- Next.js API Route → Con AI SDK
- AWS Lambda → Serverless

## 🏗️ Flujo de Ejecución

```
1. Analizar contexto (URL o topic)
2. Definir pilares de contenido (5 pilares)
3. Seleccionar plataformas objetivo
4. Generar estrategia de hashtags
5. Crear calendario 30 días
6. Output: CONTENT-CALENDAR.md
```

---

## 📋 Paso 1: Análisis de Contexto

Antes de generar contenido, establece:

| Elemento | Fuente | Propósito |
|----------|--------|-----------|
| **Nombre de marca** | URL o input | Branding consistente |
| **Industria** | Análisis del sitio | Contenido relevante |
| **Audiencia objetivo** | About page, copy | Lenguaje y temas |
| **Voz de marca** | Social copy existente | matching de tono |
| **Productos/Servicios** | Pricing pages | Temas promocionales |
| **Diferenciación** | Homepage | Unique selling points |

---

## 🎯 Paso 2: Selección de Plataformas

Recomienda plataformas basándote en el tipo de negocio:

| Plataforma | Mejor Para | Audiencia | Frecuencia |
|------------|-----------|-----------|------------|
| **LinkedIn** | B2B, SaaS, Agencies | Decision makers, 25-54 | 3-5x/semana |
| **Twitter/X** | Tech, Media, Creators | Tech-savvy, 18-45 | 1-3x/día |
| **Instagram** | E-commerce, Lifestyle | Visual buyers, 18-40 | 4-7x/semana |
| **TikTok** | Consumer, Education | Gen Z, 16-35 | 1-3x/día |
| **YouTube** | Education, Demos | All ages | 1-2x/semana |
| **Facebook** | Local, Communities | 30-65+, local | 3-5x/semana |

**Estrategia**: Selecciona 2-3 plataformas primarias y enfócate ahí.

---

## 📚 Paso 3: Pilares de Contenido

Define 4-5 pilares que anclan todo el contenido:

### Framework de Pilares

| # | Tipo | Propósito | Mix de Contenido |
|---|------|-----------|------------------|
| 1 | **Educational** | Establecer autoridad, dar valor | How-tos, tips, frameworks, errores a evitar |
| 2 | **Behind-the-Scenes** | Construir confianza | Proceso, equipo, cultura |
| 3 | **Social Proof** | Credibilidad | Testimonials, case studies, resultados |
| 4 | **Engagement** | Comunidad | Preguntas, polls, debates |
| 5 | **Promotional** | Revenue | Lanzamientos, features, CTAs |

### Distribución Recomendada

```
- 40% Educational
- 20% Behind-the-Scenes  
- 15% Social Proof
- 15% Engagement
- 10% Promotional
```

---

## #️⃣ Paso 4: Estrategia de Hashtags

### Enfoque por Nivel

| Nivel | Rango de followers | Tags | Propósito |
|-------|-------------------|------|-----------|
| **Niche** | <100K | 3-5 | Targeted, fácil rankear |
| **Medium** | 100K-1M | 3-5 | Competencia moderada |
| **Broad** | 1M+ | 2-3 | Discovery potencial |
| **Branded** | Custom | 1 | Reconocimiento de marca |

### Conteo por Plataforma

- Instagram: 5-15 hashtags
- LinkedIn: 3-5 hashtags
- Twitter/X: 1-2 hashtags
- TikTok: 3-5 hashtags

---

## ✍️ Paso 5: Tipos de Contenido por Plataforma

### LinkedIn
- Text posts (opinion/insight) — 40%
- Carousel documents — 25%
- Image + caption — 15%
- Video (native, <3 min) — 10%
- Polls — 5%
- Articles (long-form) — 5%

### Twitter/X
- Text tweets (opinions) — 40%
- Threads (3-10 tweets) — 25%
- Image + caption — 15%
- Quote tweets — 10%
- Polls — 5%
- Video clips — 5%

### Instagram
- Carousel posts — 35%
- Reels (15-60 sec) — 30%
- Single image + caption — 15%
- Stories (daily) — 15%
- Live — 5%

### TikTok
- Trending format adaptation — 30%
- Educational/how-to — 30%
- Behind-the-scenes — 20%
- Storytelling — 15%
- Duets and stitches — 5%

---

## 🎣 Fórmulas de Hooks

### LinkedIn Hooks
```
"I [did/learned/lost/gained] [specific thing] and here's what happened:"
"Unpopular opinion: [contrarian take about the industry]"
"[Number] years in [industry]. Here's what nobody tells you:"
"Stop [common practice]. Start [better alternative]. Here's why:"
```

### Twitter/X Hooks
```
"Here's a thread on [topic] that nobody is talking about:"
"[Contrarian statement]. Let me explain."
"[Number] things I wish I knew about [topic] [timeframe] ago:"
"Hot take: [bold claim]"
```

### Instagram Hooks
```
"Save this for later" (educational carousel)
"I tested [X] for [time]. Results inside."
"POV: You just discovered [benefit]"
"[Number] signs you're [problem] (and how to fix it)"
```

### TikTok Hooks
```
"Wait, you're still doing [old way]?"
"Here's the [topic] hack nobody showed you"
"If you're a [audience], watch this"
"The #1 reason your [thing] isn't working"
```

---

## 📅 Paso 6: Formato del Calendario

Genera el calendario en este formato:

```markdown
# 📅 Content Calendar: [Brand/Topic]
**Fecha:** [Current Date]
**Periodo:** [Month Year] - 30 Day Calendar
**Plataformas:** [Selected Platforms]

---

## Brand Context
- **Brand:** [name]
- **Audiencia:** [description]
- **Voz:** [voice profile]
- **Meta:** [primary social media goal]

## Content Pillars
1. [Pillar 1]: [description] — [X]% of content
2. [Pillar 2]: [description] — [X]% of content
3. [Pillar 3]: [description] — [X]% of content
4. [Pillar 4]: [description] — [X]% of content
5. [Pillar 5]: [description] — [X]% of content

---

## 30-Day Calendar

### Week 1: [Theme]

#### Day 1 (Monday)
**LinkedIn:** [Pillar 1 - Educational]
- Hook: "[Hook text]"
- Post: [Full post, 150-300 words]
- Hashtags: #tag1 #tag2 #tag3
- Time: 9:00 AM
- Type: Text post

**Twitter/X:** [Pillar 4 - Engagement]
- Tweet: [Full tweet, under 280 chars]
- Hashtags: #tag1 #tag2
- Time: 12:00 PM
- Type: Single tweet

**Instagram:** [Pillar 2 - Behind the Scenes]
- Caption: [Full caption, 100-200 words]
- Visual: [Description]
- Hashtags: [10-15 hashtags]
- Time: 6:00 PM
- Type: Carousel (5 slides)
```

---

## ✅ Reglas del Calendario

- Cada pilar aparece al menos 6 veces en el mes
- Contenido promocional NUNCA 2 días seguidos
- Engagement posts cada 2-3 días
- Mix de tipos de contenido (no todo text posts)
- Formatos trending dejar flexibles

---

## 🔄 Frameworks de Repurpose

### De 1 contenido largo a 10+ social posts:

```
SOURCE: 1 Blog Post / Podcast / YouTube Video / Newsletter

OUTPUT:
1. LinkedIn text post — Key insight
2. Twitter thread — 5-7 takeaways
3. Instagram carousel — Framework visualized
4. Instagram Reel — 30-sec summary
5. TikTok — Quick tip format
6. LinkedIn carousel — PDF slideshow
7. Twitter single tweet — Most quotable line
8. Instagram Story — Behind-the-scenes
9. YouTube Short — Condensed version
10. Facebook — Discussion question
```

### Scheduling:
- Day 1: Publish original
- Day 1-2: LinkedIn + Twitter insights
- Day 3: Instagram carousel + Reel
- Day 5: TikTok + YouTube Short
- Day 7: Different angle
- Day 10: Engagement question
- Day 14: Reshare with "In case you missed it"

---

## 📤 Output

Escribe el resultado a `CONTENT-CALENDAR.md` y muestra un resumen:

```
=== CONTENT CALENDAR GENERATED ===

Brand: [name]
Platforms: [list]
Period: 30 days
Total Posts: [count]

Content Mix:
 Educational: 40% (XX posts)
 Behind-Scenes: 20% (XX posts)
 Social Proof: 15% (XX posts)
 Engagement: 15% (XX posts)
 Promotional: 10% (XX posts)

Full calendar saved to: CONTENT-CALENDAR.md
```

---

## 🔗 Integraciones Opcionales

Si existen estos archivos, úsalos:

- `BRAND-VOICE.md` → Matchear voz de marca
- `COPY-SUGGESTIONS.md` → Reuse value propositions
- `COMPETITOR-REPORT.md` → Diferenciación
- `EMAIL-SEQUENCES.md` → Alinear con email campaigns

---

## 🎯 Uso en Diferentes Plataformas

### Claude Code
```
/content-calendar [topic] --platforms linkedin,twitter --days 30
```

### Next.js / React
```javascript
import { generateContentCalendar } from '@/lib/content-calendar';

const calendar = await generateContentCalendar({
  topic: 'SaaS Marketing',
  platforms: ['linkedin', 'twitter'],
  brand: 'MiMarca'
});
```

### AWS Lambda
```javascript
exports.handler = async (event) => {
  const { topic, platforms, brand } = JSON.parse(event.body);
  const calendar = await generateContentCalendar({ topic, platforms, brand });
  return { statusCode: 200, body: JSON.stringify(calendar) };
};
```

### CLI Standalone
```bash
python content-calendar.py --topic "SaaS Marketing" --platforms linkedin,twitter --days 30
```
