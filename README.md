# 📚✨ AI Moral Story Generator - Enhanced Edition

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**Transform any image into a magical moral story with AI-powered narration in 15+ languages!**

[Quick Start](#-quick-start) • [Features](#-features) • [Mobile Setup](#-mobile-deployment) • [Demo](#-demo)

</div>

---

## 🌟 Overview

This enhanced AI Story Generator creates engaging, educational moral stories from any image - with voice narration, multi-language support, and cartoon scene descriptions. Perfect for parents, teachers, and anyone who loves storytelling!

### What Makes This Special?

- 🎙️ **Audio Narration** - Listen to stories with natural voice synthesis
- 🌍 **15+ Languages** - Stories and audio in multiple languages
- 💾 **Persistent Settings** - No need to re-enter API key every time
- 🎨 **Cartoon Scenes** - AI-generated descriptions for visual illustrations
- 📱 **Mobile-Friendly** - Works beautifully on phones and tablets
- ⚡ **Fast Generation** - Complete story with audio in ~30 seconds

---

## ✨ Features

### 🎯 Core Features

| Feature | Description |
|---------|-------------|
| **Image Analysis** | Upload photos, cartoons, toys, or drawings |
| **AI Story Generation** | Powered by Google Gemini AI |
| **Voice Narration** | Text-to-speech in multiple languages |
| **Multi-language** | English, Hindi, Tamil, Spanish, French, German, Chinese, Japanese, Korean, Portuguese, Russian, Arabic, Italian, Telugu, Bengali, Marathi |
| **Age Appropriate** | Stories tailored for different age groups (5-8, 9-12, 13-17, All Ages) |
| **Moral Themes** | 10 genres: Adventure, Friendship, Wisdom, Kindness, Courage, Honesty, Family, Environment, Perseverance, Gratitude |
| **Customizable Length** | Short (1-2 min), Medium (3-5 min), Long (5-7 min) |
| **Audio Speed Control** | Slow, Normal, or Fast narration |
| **Download Options** | Save story as text and audio files |
| **Scene Descriptions** | AI-generated cartoon illustration ideas |

### 🎨 Story Customization

- **10 Moral Genres** to choose from
- **4 Age Groups** for appropriate content
- **3 Story Lengths** for different reading times
- **Voice Speed Control** for better listening
- **Family-Safe Content** - No violence, horror, or inappropriate themes

### 📱 Mobile-First Design

- Responsive layout for all screen sizes
- Touch-friendly interface
- Collapsible settings panel
- Optimized for portrait and landscape modes
- Add to home screen capability

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Google Gemini API key (free)

### Installation

1. **Clone or download this repository**

2. **Install dependencies:**

   **Linux/Mac:**
   ```bash
   chmod +x start.sh
   ./start.sh
   ```

   **Windows:**
   ```bash
   start.bat
   ```

   **Or manually:**
   ```bash
   pip install -r requirements.txt
   streamlit run story_generator_enhanced.py
   ```

3. **Get your FREE Google Gemini API key:**
   - Visit: https://aistudio.google.com/app/apikey
   - Sign in with Google
   - Click "Create API Key"
   - Copy the key

4. **Open the app:**
   - Automatically opens at `http://localhost:8501`
   - Enter your API key in Settings (saved automatically!)
   - Start creating stories!

---

## 📱 Mobile Deployment

### Option 1: Streamlit Cloud (Recommended - FREE)

**Perfect for sharing with family and friends!**

1. Create a GitHub account
2. Upload these files to a new repository:
   - `story_generator_enhanced.py`
   - `requirements.txt`
3. Go to https://streamlit.io/cloud
4. Click "New app"
5. Connect GitHub and select your repository
6. Deploy!

**You'll get a URL like:** `https://yourapp.streamlit.app`

**To use as mobile app:**
- Open URL on phone
- Add to home screen (see instructions below)
- Enjoy like a native app!

### Option 2: Local WiFi Access

**For quick testing on your phone:**

1. Run on computer:
   ```bash
   streamlit run story_generator_enhanced.py --server.address 0.0.0.0
   ```

2. Find your computer's IP:
   - Windows: `ipconfig`
   - Mac/Linux: `ifconfig`

3. On phone (same WiFi):
   - Open browser
   - Go to `http://YOUR_IP:8501`

### Option 3: Public Access (Ngrok)

**Share with anyone, anywhere:**

1. Install ngrok: https://ngrok.com/download
2. Run app: `streamlit run story_generator_enhanced.py`
3. In new terminal: `ngrok http 8501`
4. Share the ngrok URL!

### 📲 Add to Home Screen

**iPhone/iPad:**
1. Open in Safari
2. Tap Share button
3. "Add to Home Screen"
4. Tap "Add"

**Android:**
1. Open in Chrome
2. Tap menu (⋮)
3. "Add to Home screen"
4. Tap "Add"

---

## 🎯 How to Use

1. **First Time Setup:**
   - Open Settings (⚙️)
   - Enter your Google Gemini API key
   - It's saved automatically!

2. **Create a Story:**
   - Upload an image or take a photo
   - Choose your preferences (language, genre, age group)
   - Click "Generate Story with Audio"
   - Wait ~30 seconds

3. **Enjoy:**
   - Read the story
   - Listen to audio narration
   - View cartoon scene descriptions
   - Download text and audio files

4. **Generate More:**
   - Click "Generate New Story" for different versions
   - Try different languages!
   - Adjust voice speed as needed

---

## 🎨 Example Use Cases

### For Parents:
- 🌙 Bedtime stories from family photos
- 📚 Educational tales from toy pictures
- 🎓 Language learning with multi-lingual stories
- 👨‍👩‍👧 Family bonding activity

### For Teachers:
- 📖 Creative writing inspiration
- 🌍 Cultural education with different languages
- 🎯 Moral education lessons
- 🎨 Art and storytelling combined

### For Kids:
- 🎮 Interactive storytelling
- 🎨 Bring drawings to life
- 🗣️ Listen and learn
- 🌟 Imagination development

---

## 🛠️ Technical Stack

- **Frontend:** Streamlit
- **AI/ML:** Google Gemini (Generative AI)
- **Image Processing:** OpenCV, Pillow
- **Audio:** gTTS (Google Text-to-Speech)
- **Languages:** Python 3.8+

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| Image Analysis | 5-10 seconds |
| Story Generation | 10-15 seconds |
| Audio Creation | 5-10 seconds |
| **Total Time** | **~30 seconds** |
| Audio File Size | 200 KB - 2 MB |
| Supported Languages | 15+ |

---

## 🔒 Privacy & Security

- ✅ API key stored locally on your device
- ✅ Settings saved in user home directory
- ✅ No data sent to third parties (except Google Gemini API)
- ✅ Images processed temporarily, not stored
- ✅ Audio generated on-demand

---

## 🎨 Adding Full Image Generation

Current version provides **scene descriptions**. For actual images:

### Option A: DALL-E (Paid - Best Quality)
```python
from openai import OpenAI

client = OpenAI(api_key="your-key")
response = client.images.generate(
    model="dall-e-3",
    prompt=f"Cartoon style: {scene}",
    size="1024x1024"
)
```

### Option B: Free Alternatives
- **Craiyon:** https://www.craiyon.com
- **Leonardo.ai:** https://leonardo.ai (free tier)
- **Stable Diffusion:** https://huggingface.co/spaces/stabilityai/stable-diffusion

---

## 🐛 Troubleshooting

### Common Issues:

**Audio not playing?**
- Check internet connection (gTTS needs online access)
- Try different browser
- Ensure audio permissions allowed

**API key not saving?**
- Check file permissions
- Settings stored at: `~/.story_generator_settings.json`
- Try entering key again

**Slow generation?**
- Free API has rate limits
- Try shorter story length
- Check internet speed

**Mobile layout issues?**
- Update Streamlit: `pip install --upgrade streamlit`
- Clear browser cache
- Try landscape mode

---

## 🎯 Tips for Best Results

1. **Image Quality:**
   - Use clear, well-lit images
   - Avoid blurry or dark photos
   - Center main subjects

2. **Story Generation:**
   - Be patient during generation
   - Try different genres for variety
   - Adjust age group for complexity

3. **Audio:**
   - Start with Normal speed
   - Use Slow for young children
   - Try different languages!

4. **Mobile Usage:**
   - Use portrait mode for story reading
   - Landscape for settings
   - Add to home screen for quick access

---

## 📝 Future Enhancements

Possible additions:
- [ ] Real image generation integration
- [ ] Story collections/library
- [ ] User accounts
- [ ] Share stories with friends
- [ ] More voice options
- [ ] Offline mode
- [ ] Story templates
- [ ] Interactive elements

---

## 🤝 Contributing

Feel free to:
- Add more languages
- Improve UI/UX
- Add new features
- Fix bugs
- Optimize performance

---

## 📜 License

MIT License - Free to use for personal and educational purposes.

---

## 🙏 Acknowledgments

- **Google Gemini** - AI story generation
- **gTTS** - Text-to-speech
- **Streamlit** - Beautiful web framework
- **OpenCV** - Image processing

---

## 📧 Support

Having issues? Try these:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review error messages in the app
3. Verify API key is valid
4. Ensure stable internet connection

---

<div align="center">

**Made with ❤️ for storytellers everywhere**

⭐ Star this repo if you find it helpful!

[Back to Top](#-ai-moral-story-generator---enhanced-edition)

</div>
