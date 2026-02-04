# 📱 AI Story Generator - Setup Guide

## 🌟 New Features Added

### ✅ What's New:
1. **🎙️ Voice Narration** - Stories are read aloud with adjustable speed
2. **🌍 Multi-language Support** - 15+ languages including Hindi, Tamil, Spanish, etc.
3. **💾 Persistent Settings** - API key and preferences saved automatically
4. **🎨 Cartoon Image Descriptions** - AI-generated scene descriptions for illustrations
5. **📱 Mobile-Friendly Design** - Responsive layout for phones and tablets
6. **⚡ Enhanced UI/UX** - Better progress tracking and visual feedback

---

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Get Your Free API Key

1. Visit: https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

### Step 3: Run the App

```bash
streamlit run story_generator_enhanced.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📱 Deploy as Mobile Web App

### Option 1: Streamlit Cloud (Free & Easy)

1. **Create a GitHub account** (if you don't have one)
2. **Create a new repository** and upload:
   - `story_generator_enhanced.py`
   - `requirements.txt`

3. **Deploy on Streamlit Cloud:**
   - Go to https://streamlit.io/cloud
   - Click "New app"
   - Connect your GitHub repository
   - Select your repository and file
   - Click "Deploy"

4. **Access from mobile:**
   - You'll get a URL like: `https://yourapp.streamlit.app`
   - Open this URL on your phone
   - Add to home screen for app-like experience

### Option 2: Local Network Access (For Testing)

**On your computer:**
```bash
streamlit run story_generator_enhanced.py --server.address 0.0.0.0
```

**On your phone:**
1. Make sure your phone is on the same WiFi network
2. Find your computer's IP address:
   - Windows: Run `ipconfig` in CMD
   - Mac/Linux: Run `ifconfig` or `ip addr`
3. Open browser on phone: `http://YOUR_IP_ADDRESS:8501`

### Option 3: Ngrok (Public Access)

1. **Install ngrok:** https://ngrok.com/download

2. **Run your app:**
```bash
streamlit run story_generator_enhanced.py
```

3. **In another terminal:**
```bash
ngrok http 8501
```

4. **Access from anywhere:**
   - Ngrok will give you a public URL
   - Use this URL on any device, anywhere

---

## 📱 Add to Phone Home Screen

### iPhone/iPad:
1. Open the app URL in Safari
2. Tap the Share button (square with arrow)
3. Scroll and tap "Add to Home Screen"
4. Tap "Add" in the top right

### Android:
1. Open the app URL in Chrome
2. Tap the three dots menu (⋮)
3. Tap "Add to Home screen"
4. Tap "Add"

---

## 🎨 Full Image Generation (Optional)

The current app provides **cartoon scene descriptions**. For actual image generation:

### Option A: Use DALL-E API (Paid)
```python
# Add to your code:
from openai import OpenAI

def generate_dalle_images(scene_description):
    client = OpenAI(api_key="your-openai-key")
    response = client.images.generate(
        model="dall-e-3",
        prompt=f"Cartoon style illustration: {scene_description}",
        size="1024x1024",
        quality="standard",
        n=1
    )
    return response.data[0].url
```

### Option B: Use Free Alternatives
- **Craiyon** (free): https://www.craiyon.com
- **Leonardo.ai** (free tier): https://leonardo.ai
- **Stable Diffusion** (self-hosted): https://github.com/AUTOMATIC1111/stable-diffusion-webui

---

## 🔧 Troubleshooting

### Audio Not Working?
```bash
# Install additional dependencies
pip install playsound pygame
```

### API Key Not Saving?
- Check file permissions in your home directory
- The settings are saved to: `~/.story_generator_settings.json`

### Mobile Layout Issues?
- Make sure you're using the latest Streamlit version
- Clear browser cache
- Try landscape mode for better view

### Language Audio Not Working?
- gTTS requires internet connection
- Some languages may have limited voice support
- Try switching to English if issues persist

---

## 🎯 Usage Tips

### For Best Results:
1. **Clear Images:** Upload well-lit, focused images
2. **Diverse Subjects:** Works with toys, people, animals, drawings
3. **API Key:** Enter it once - it's saved automatically
4. **Language Selection:** Choose before generating for translated stories
5. **Audio Speed:** Adjust based on age group (Slow for young children)

### Perfect For:
- 📚 Bedtime stories
- 🎓 Educational content
- 👨‍👩‍👧 Family bonding
- 🌍 Language learning
- 🎨 Creative inspiration

---

## 💡 Feature Details

### Voice Narration
- **Supported Languages:** 15+ languages
- **Speed Options:** Slow, Normal, Fast
- **Format:** MP3 (downloadable)
- **Quality:** High-quality TTS via Google

### Story Generation
- **Genres:** 10 different moral themes
- **Age Groups:** 5-8, 9-12, 13-17, All Ages
- **Lengths:** Short (1-2 min), Medium (3-5 min), Long (5-7 min)
- **Safety:** No violence, horror, or inappropriate content

### Persistent Settings
- API key saved securely
- All preferences remembered
- Cross-session consistency
- Easy reset option

---

## 📊 Performance

### Typical Generation Time:
- Image Analysis: 5-10 seconds
- Story Generation: 10-15 seconds
- Audio Creation: 5-10 seconds
- **Total:** ~30 seconds for complete experience

### File Sizes:
- Short story audio: ~200-500 KB
- Medium story audio: ~500 KB - 1 MB
- Long story audio: ~1-2 MB

---

## 🛡️ Privacy & Security

- ✅ API key stored locally on your device
- ✅ No data sent to third parties (except Google Gemini API)
- ✅ Images processed temporarily
- ✅ Audio files generated on-demand
- ✅ Settings stored in user home directory

---

## 🆘 Support & Updates

### Need Help?
1. Check the troubleshooting section above
2. Review error messages in the app
3. Ensure API key is valid and has quota
4. Check internet connection

### Customization Ideas:
- Add more languages
- Integrate image generation APIs
- Add story sharing features
- Create story collections
- Add user profiles

---

## 📝 License

This is an enhanced version of the original story generator app.
Free to use for personal and educational purposes.

---

## 🎉 Enjoy Creating Stories!

**Happy Storytelling! 📚✨**

For questions or suggestions, feel free to enhance and customize the app further!
