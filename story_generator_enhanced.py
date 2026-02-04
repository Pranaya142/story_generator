import streamlit as st
import cv2
import numpy as np
from PIL import Image
import google.generativeai as genai
import base64
import io
import os
import json
from gtts import gTTS
from pathlib import Path
import tempfile
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Moral Story Generator",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for mobile-friendly UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
        font-weight: bold;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .story-container {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin-top: 1rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .image-gallery {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 1rem;
        margin-top: 1rem;
    }
    .generated-image {
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3rem;
        font-weight: bold;
    }
    .audio-container {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 10px;
        margin-top: 1rem;
    }
    /* Mobile responsive */
    @media (max-width: 768px) {
        .main-header {
            font-size: 1.5rem;
        }
        .sub-header {
            font-size: 0.9rem;
        }
        .story-container {
            padding: 1rem;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'story' not in st.session_state:
    st.session_state.story = None
if 'image_description' not in st.session_state:
    st.session_state.image_description = None
if 'audio_file' not in st.session_state:
    st.session_state.audio_file = None
if 'story_images' not in st.session_state:
    st.session_state.story_images = []
if 'settings' not in st.session_state:
    st.session_state.settings = load_settings()

# Language options with their codes
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese": "zh-cn",
    "Japanese": "ja",
    "Korean": "ko",
    "Portuguese": "pt",
    "Russian": "ru",
    "Arabic": "ar",
    "Italian": "it",
    "Tamil": "ta",
    "Telugu": "te",
    "Bengali": "bn",
    "Marathi": "mr"
}

def load_settings():
    """Load saved settings from file"""
    settings_file = Path.home() / '.story_generator_settings.json'
    if settings_file.exists():
        try:
            with open(settings_file, 'r') as f:
                return json.load(f)
        except:
            pass
    return {
        'api_key': '',
        'genre': 'Adventure',
        'age_group': 'Children (5-8 years)',
        'story_length': 'Medium (3-5 min read)',
        'language': 'English',
        'voice_speed': 'Normal'
    }

def save_settings(settings):
    """Save settings to file"""
    settings_file = Path.home() / '.story_generator_settings.json'
    try:
        with open(settings_file, 'w') as f:
            json.dump(settings, f)
    except:
        pass

def get_gemini_model(api_key):
    """Get a working Gemini model"""
    genai.configure(api_key=api_key)
    
    try:
        available_models = []
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                available_models.append(m.name)
        
        if not available_models:
            raise Exception("No models available. Please check your API key.")
        
        model_name = available_models[0]
        return genai.GenerativeModel(model_name)
        
    except Exception as e:
        fallback_models = [
            'gemini-2.0-flash-exp',
            'models/gemini-2.0-flash-exp',
            'gemini-1.5-flash-002',
            'models/gemini-1.5-flash',
            'gemini-1.5-flash',
            'models/gemini-1.5-pro',
            'gemini-1.5-pro',
            'gemini-pro'
        ]
        
        for model_name in fallback_models:
            try:
                return genai.GenerativeModel(model_name)
            except:
                continue
        
        raise Exception("Could not find a working model. Please check your API key.")

def analyze_image_with_gemini(api_key, image):
    """Analyze image using Gemini's vision capabilities"""
    try:
        model = get_gemini_model(api_key)
        
        prompt = """Analyze this image in detail. Describe:
1. Main subjects/characters (people, animals, toys, objects)
2. Setting and environment
3. Actions or activities happening
4. Emotions or mood conveyed
5. Any symbolic elements

Be descriptive but concise. This will be used to generate a moral story."""
        
        response = model.generate_content([prompt, image])
        return response.text
    except Exception as e:
        return f"Error analyzing image: {str(e)}"

def generate_moral_story(api_key, image_description, genre, age_group, story_length, language):
    """Generate a moral story based on image description"""
    try:
        model = get_gemini_model(api_key)
        
        length_guide = {
            "Short (1-2 min read)": "200-300 words",
            "Medium (3-5 min read)": "400-600 words",
            "Long (5-7 min read)": "700-1000 words"
        }
        
        language_instruction = f"in {language}" if language != "English" else ""
        
        prompt = f"""Based on this image description, create an engaging moral story {language_instruction}:

IMAGE DESCRIPTION:
{image_description}

REQUIREMENTS:
- Genre: {genre}
- Target audience: {age_group}
- Length: {length_guide[story_length]}
- Language: {language}
- Include a clear moral lesson
- Make it engaging and age-appropriate
- DO NOT include any horror, crime, violence, or scary elements
- Use vivid descriptions and dialogue where appropriate
- End with a meaningful conclusion that reinforces the moral

Create a captivating story that teaches an important life lesson."""

        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating story: {str(e)}"

def generate_story_images(api_key, story, num_images=3):
    """Generate cartoon illustrations for the story using Gemini"""
    try:
        model = get_gemini_model(api_key)
        
        # Extract key scenes from the story
        prompt = f"""Based on this story, describe {num_images} key visual scenes that would make great cartoon illustrations.
For each scene, provide:
1. A detailed visual description suitable for image generation
2. The scene should be colorful, cartoon-style, child-friendly

Story:
{story}

Format your response as:
Scene 1: [description]
Scene 2: [description]
Scene 3: [description]"""
        
        response = model.generate_content(prompt)
        scene_descriptions = response.text
        
        # Note: Actual image generation would require Imagen or DALL-E API
        # For now, we'll return the scene descriptions
        return scene_descriptions
        
    except Exception as e:
        return f"Error generating image descriptions: {str(e)}"

def text_to_speech(text, language_code, speed='Normal'):
    """Convert text to speech using gTTS"""
    try:
        # Adjust speed
        slow = True if speed == 'Slow' else False
        
        # Create TTS object
        tts = gTTS(text=text, lang=language_code, slow=slow)
        
        # Save to temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
        tts.save(temp_file.name)
        
        return temp_file.name
    except Exception as e:
        st.error(f"Error generating audio: {str(e)}")
        return None

def process_image_with_opencv(image):
    """Process image using OpenCV for display enhancements"""
    opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    enhanced = cv2.convertScaleAbs(opencv_image, alpha=1.1, beta=10)
    rgb_image = cv2.cvtColor(enhanced, cv2.COLOR_BGR2RGB)
    return Image.fromarray(rgb_image)

# Main UI
st.markdown('<h1 class="main-header">📚 AI Story Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Upload an image • Get a beautiful story • Listen in any language!</p>', unsafe_allow_html=True)

# Settings in expandable section (mobile-friendly)
with st.expander("⚙️ Settings & Preferences", expanded=not st.session_state.settings.get('api_key')):
    
    # API Key
    api_key_input = st.text_input(
        "🔑 Google Gemini API Key",
        value=st.session_state.settings.get('api_key', ''),
        type="password",
        help="Get your free API key from https://aistudio.google.com/app/apikey"
    )
    
    if api_key_input != st.session_state.settings.get('api_key', ''):
        st.session_state.settings['api_key'] = api_key_input
        save_settings(st.session_state.settings)
    
    st.markdown("---")
    
    col_s1, col_s2 = st.columns(2)
    
    with col_s1:
        genre = st.selectbox(
            "📖 Genre",
            [
                "Adventure",
                "Friendship",
                "Wisdom & Learning",
                "Kindness & Compassion",
                "Courage & Bravery",
                "Honesty & Truth",
                "Family Values",
                "Environmental Awareness",
                "Perseverance",
                "Gratitude"
            ],
            index=[
                "Adventure",
                "Friendship",
                "Wisdom & Learning",
                "Kindness & Compassion",
                "Courage & Bravery",
                "Honesty & Truth",
                "Family Values",
                "Environmental Awareness",
                "Perseverance",
                "Gratitude"
            ].index(st.session_state.settings.get('genre', 'Adventure'))
        )
        
        age_group = st.selectbox(
            "👥 Age Group",
            [
                "Children (5-8 years)",
                "Pre-teens (9-12 years)",
                "Teenagers (13-17 years)",
                "All Ages"
            ],
            index=[
                "Children (5-8 years)",
                "Pre-teens (9-12 years)",
                "Teenagers (13-17 years)",
                "All Ages"
            ].index(st.session_state.settings.get('age_group', 'Children (5-8 years)'))
        )
    
    with col_s2:
        language = st.selectbox(
            "🌍 Language",
            list(LANGUAGES.keys()),
            index=list(LANGUAGES.keys()).index(st.session_state.settings.get('language', 'English'))
        )
        
        story_length = st.selectbox(
            "📏 Story Length",
            [
                "Short (1-2 min read)",
                "Medium (3-5 min read)",
                "Long (5-7 min read)"
            ],
            index=[
                "Short (1-2 min read)",
                "Medium (3-5 min read)",
                "Long (5-7 min read)"
            ].index(st.session_state.settings.get('story_length', 'Medium (3-5 min read)'))
        )
    
    col_s3, col_s4 = st.columns(2)
    
    with col_s3:
        voice_speed = st.selectbox(
            "🎙️ Voice Speed",
            ["Slow", "Normal", "Fast"],
            index=["Slow", "Normal", "Fast"].index(st.session_state.settings.get('voice_speed', 'Normal'))
        )
    
    with col_s4:
        generate_images = st.checkbox(
            "🎨 Generate Cartoon Images",
            value=True,
            help="Generate AI cartoon illustrations for the story"
        )
    
    # Update settings
    st.session_state.settings.update({
        'genre': genre,
        'age_group': age_group,
        'story_length': story_length,
        'language': language,
        'voice_speed': voice_speed
    })
    save_settings(st.session_state.settings)

# Main content
st.markdown("### 📸 Upload Your Image")

# Image upload options
upload_option = st.radio(
    "Choose input method:",
    ["📁 Upload from device", "📷 Take a photo"],
    horizontal=True,
    label_visibility="collapsed"
)

uploaded_image = None

col_upload1, col_upload2 = st.columns([2, 1])

with col_upload1:
    if "Upload" in upload_option:
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=['png', 'jpg', 'jpeg', 'webp'],
            help="Upload a clear image for best results",
            label_visibility="collapsed"
        )
        if uploaded_file is not None:
            uploaded_image = Image.open(uploaded_file)
    else:
        camera_image = st.camera_input("Take a picture", label_visibility="collapsed")
        if camera_image is not None:
            uploaded_image = Image.open(camera_image)

if uploaded_image is not None:
    with col_upload2:
        st.image(uploaded_image, caption="Your Image", use_container_width=True)
    
    # Generate story button
    if st.button("✨ Generate Story with Audio", type="primary", use_container_width=True):
        api_key = st.session_state.settings.get('api_key', '')
        
        if not api_key:
            st.error("⚠️ Please enter your Google Gemini API key in Settings!")
        else:
            # Progress tracking
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Step 1: Analyze image
            status_text.text("🔍 Analyzing your image...")
            progress_bar.progress(20)
            image_description = analyze_image_with_gemini(api_key, uploaded_image)
            st.session_state.image_description = image_description
            
            # Step 2: Generate story
            status_text.text("✍️ Crafting your moral story...")
            progress_bar.progress(40)
            story = generate_moral_story(
                api_key,
                image_description,
                genre,
                age_group,
                story_length,
                language
            )
            st.session_state.story = story
            
            # Step 3: Generate audio
            status_text.text("🎙️ Creating audio narration...")
            progress_bar.progress(60)
            language_code = LANGUAGES[language]
            audio_file = text_to_speech(story, language_code, voice_speed)
            st.session_state.audio_file = audio_file
            
            # Step 4: Generate cartoon images (optional)
            if generate_images:
                status_text.text("🎨 Generating cartoon illustrations...")
                progress_bar.progress(80)
                story_images = generate_story_images(api_key, story, num_images=3)
                st.session_state.story_images = story_images
            
            progress_bar.progress(100)
            status_text.text("✅ Story generated successfully!")
            st.balloons()

# Display story and audio
if st.session_state.story:
    st.markdown("---")
    st.markdown("### 📖 Your Moral Story")
    
    # Story container
    st.markdown('<div class="story-container">', unsafe_allow_html=True)
    st.markdown(f"**Genre:** {st.session_state.settings['genre']} | **Age Group:** {st.session_state.settings['age_group']} | **Language:** {st.session_state.settings['language']}")
    st.markdown("---")
    st.markdown(st.session_state.story)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Audio player
    if st.session_state.audio_file:
        st.markdown("### 🎧 Listen to Your Story")
        st.markdown('<div class="audio-container">', unsafe_allow_html=True)
        
        try:
            with open(st.session_state.audio_file, 'rb') as audio_file:
                audio_bytes = audio_file.read()
                st.audio(audio_bytes, format='audio/mp3')
        except Exception as e:
            st.error(f"Error loading audio: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Download options
    col_d1, col_d2, col_d3 = st.columns(3)
    
    with col_d1:
        st.download_button(
            label="📄 Download Story (Text)",
            data=st.session_state.story,
            file_name=f"moral_story_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    with col_d2:
        if st.session_state.audio_file:
            try:
                with open(st.session_state.audio_file, 'rb') as audio_file:
                    audio_bytes = audio_file.read()
                    st.download_button(
                        label="🎵 Download Audio",
                        data=audio_bytes,
                        file_name=f"story_audio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3",
                        mime="audio/mp3",
                        use_container_width=True
                    )
            except:
                pass
    
    with col_d3:
        if st.button("🔄 Generate New Story", use_container_width=True):
            st.session_state.story = None
            st.session_state.audio_file = None
            st.session_state.story_images = []
            st.rerun()
    
    # Display cartoon image descriptions
    if st.session_state.story_images:
        st.markdown("### 🎨 Story Scene Descriptions")
        with st.expander("View Cartoon Scene Ideas", expanded=True):
            st.markdown(st.session_state.story_images)
            st.info("💡 **Note:** Full image generation requires additional API integration (DALL-E or Imagen). These are scene descriptions you can use with image generation tools.")
    
    # Image analysis
    with st.expander("🔍 View Image Analysis"):
        st.write(st.session_state.image_description)

else:
    # Welcome message
    st.info("👆 Upload an image or take a photo to get started!")
    
    st.markdown("### ✨ What you'll get:")
    col_f1, col_f2, col_f3 = st.columns(3)
    
    with col_f1:
        st.markdown("**📖 Moral Story**")
        st.markdown("A beautiful, age-appropriate story with life lessons")
    
    with col_f2:
        st.markdown("**🎙️ Audio Narration**")
        st.markdown("Listen to your story in your chosen language")
    
    with col_f3:
        st.markdown("**🎨 Scene Descriptions**")
        st.markdown("Cartoon illustration ideas for your story")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 1rem;'>
    <p>🌟 Built with AI • Streamlit • OpenCV • Google Gemini • gTTS</p>
    <p style='font-size: 0.8rem;'>Family-friendly stories in 15+ languages • Voice narration • Cartoon visuals</p>
    </div>
    """,
    unsafe_allow_html=True
)
