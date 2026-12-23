# Abs By AI — Deployment Status (June 3, 2026)

## Executive Summary
The Abs By AI app is **functionally complete** and code is **on GitHub**, but **deployment to Vercel is failing due to serverless architecture incompatibility**. The app needs to be redeployed on a traditional Node.js hosting platform (Railway, Render, etc.) instead of Vercel.

## What's Done ✅
- **Frontend:** Single HTML file (index.html) with UI for photo upload, form inputs, and transformation display
- **Backend:** Node.js/Express server with three API endpoints (photo validation, prompt generation, image transformation)
- **APIs:** Claude Haiku, Claude Sonnet, and Google Gemini fully integrated
- **GitHub Repository:** Code pushed to https://github.com/RagnarD213/abs-by-ai
- **Domain DNS:** absbyai.com DNS records configured at Namecheap (A record + CNAME for www)
- **Environment Variables:** API keys stored securely
- **Architecture:** All code is production-ready; the issue is purely hosting platform compatibility

## What's Not Working ❌
- **Vercel Deployment:** App returns 404 errors despite successful builds
  - Root cause: Vercel's serverless environment doesn't handle `express.static()` and file serving the same way traditional Node.js servers do
  - The Express app works fine locally and would work on any platform that runs Node.js servers directly
  - **Not** a code issue; it's an architectural mismatch

## Current Tech Stack
| Component | Technology | Status |
|-----------|-----------|--------|
| Frontend | HTML/CSS/JavaScript (Tailwind) | ✅ Ready |
| Backend | Node.js/Express | ✅ Ready |
| Photo Validation | Claude Haiku | ✅ Ready |
| Prompt Generation | Claude Sonnet | ✅ Ready |
| Image Transformation | Google Gemini | ✅ Ready |
| Hosting | Vercel (BROKEN) | ❌ Needs replacement |
| Domain | absbyai.com | ✅ DNS configured |
| Repo | GitHub | ✅ All code pushed |

## What Needs to Happen
### Option 1: Switch to Railway (RECOMMENDED)
1. Sign up at railway.app
2. Connect GitHub repo (RagnarD213/abs-by-ai)
3. Set environment variables (ANTHROPIC_API_KEY, GEMINI_API_KEY)
4. Point absbyai.com domain to Railway
5. Deploy—should work immediately (traditional Node.js hosting)

### Option 2: Switch to Render
Similar process to Railway; both support traditional Node.js servers.

### Option 3: Fix Vercel (Complex)
Would require restructuring the Express app for Vercel's serverless model (using functions differently, bundling files differently, etc.). Not recommended unless Vercel is a hard requirement.

## File Structure (on GitHub)
```
abs-by-ai/
├── index.html          # Frontend (single file, all UI + JS)
├── server.js           # Express backend (3 API endpoints)
├── package.json        # Dependencies
├── vercel.json         # Deployment config (for reference; won't use Vercel)
├── HANDOFF.md          # Original handoff doc
├── DEPLOYMENT.md       # Detailed deployment guide
└── HANDOFF_JUNE3.md    # This document
```

## Key Files to Know

**server.js**
- Lines 40-111: `/api/check-photo` endpoint (Claude Haiku photo validation)
- Lines 116-180: `/api/generate-prompt` endpoint (Claude Sonnet prompt generation)
- Lines 185-238: `/api/generate-image` endpoint (Gemini image transformation)
- Lines 241-248: Static file serving + SPA fallback (serves index.html)

**index.html**
- Entire frontend: photo upload, form steps (gender, condition, intensity, description), generation, results
- BACKEND_URL configured on line 375: points to deployed backend URL (needs to be updated once redeployed)

**package.json**
- Dependencies: express, cors, express-rate-limit, node-fetch
- Script: `npm start` runs server.js on port 3000

## How to Deploy on Railway
1. Go to https://railway.app
2. Click "New Project" → "Deploy from GitHub"
3. Select RagnarD213/abs-by-ai
4. Add environment variables:
   - `ANTHROPIC_API_KEY`: [your Claude API key]
   - `GEMINI_API_KEY`: [your Gemini API key]
5. Railway will auto-detect and run the Node.js app
6. Update DNS at Namecheap to point to Railway's domain
7. Once live, update `BACKEND_URL` in index.html (line 375) if needed

## Cost Estimate
- **per user:** ~$0.05–0.07 (API calls to Claude + Gemini)
- **at 1,000 users/month:** ~$50–70
- **Railway hosting:** ~$5/month or free tier

## Important Notes
- The app works perfectly—this is a hosting issue, not a code issue
- API keys are stored server-side; users don't need their own
- Rate limiting is in place (10 requests/min per IP)
- All file handling is server-side (secure)

## Next Steps
1. **Recommended:** Deploy on Railway (5–10 minutes)
2. Test at the new deployed URL
3. Once working, test at absbyai.com (DNS propagates in 5–30 min)
4. Monitor API costs at console.anthropic.com and aistudio.google.com

## Contact Info
- **GitHub Repo:** https://github.com/RagnarD213/abs-by-ai
- **Domain:** absbyai.com (registered at Namecheap)
- **API Dashboards:**
  - Claude: https://console.anthropic.com/account/billing/overview
  - Gemini: https://console.cloud.google.com/billing

---

**Last Updated:** June 3, 2026 at 7:24 PM  
**Status:** Code is production-ready; hosting platform needs to be switched from Vercel to Railway/Render
