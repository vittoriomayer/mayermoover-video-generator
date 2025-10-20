import os
import requests
from PIL import Image, ImageDraw, ImageFont
import json
from datetime import datetime
import uuid
from moviepy.editor import *
from moviepy.video.fx.all import resize
import numpy as np
from bs4 import BeautifulSoup
import cv2
from mayermoover_scraper import MayerMooverScraper
from industrial_background import IndustrialBackgroundGenerator

class VideoGenerator:
    def __init__(self):
        self.output_folder = 'output'
        self.temp_folder = 'temp'
        self.product_images_folder = 'product_images'
        os.makedirs(self.output_folder, exist_ok=True)
        os.makedirs(self.temp_folder, exist_ok=True)
        os.makedirs(self.product_images_folder, exist_ok=True)

        # Initialize scraper and background generator
        self.scraper = MayerMooverScraper()
        self.bg_generator = IndustrialBackgroundGenerator()

    def create_video(self, gender, script, products, logo_path):
        """
        Main method to create a complete video
        """
        print(f"Starting video generation...")
        print(f"Gender: {gender}, Script length: {len(script)}, Products: {len(products)}")

        # 1. Generate AI avatar with professional uniform
        avatar_path = self.generate_avatar(gender)

        # 2. Generate speech audio from script
        audio_path = self.generate_speech(script)

        # 3. Fetch product images and info from MayerMoover.com
        product_scenes = []
        for product in products:
            scene_data = self.fetch_and_create_product_scene(product, logo_path)
            if scene_data:
                product_scenes.append(scene_data)

        # 4. Create video composition
        video_path = self.compose_video(
            avatar_path=avatar_path,
            audio_path=audio_path,
            product_scenes=product_scenes,
            logo_path=logo_path,
            script=script
        )

        return video_path

    def generate_avatar(self, gender):
        """
        Generate a realistic AI avatar with professional uniform
        Uses text-to-image AI API (placeholder for actual implementation)
        """
        print(f"Generating {gender} avatar...")

        # Prompt for realistic professional person
        uniform_type = "business suit with company logo"
        prompt = f"Professional photorealistic portrait of a {gender} person wearing a {uniform_type}, "
        prompt += "corporate professional, business attire, studio lighting, professional headshot, "
        prompt += "neutral background, high quality, 4K resolution, corporate employee"

        # Placeholder: In production, use DALL-E, Midjourney API, or Stable Diffusion
        # For now, create a placeholder image
        avatar_path = os.path.join(self.temp_folder, f'avatar_{gender}_{uuid.uuid4().hex[:8]}.png')

        # Create placeholder avatar
        img = Image.new('RGB', (1024, 1024), color=(200, 200, 220))
        draw = ImageDraw.Draw(img)

        # Draw simple avatar placeholder
        # Head
        draw.ellipse([312, 200, 712, 600], fill=(255, 220, 177), outline=(0, 0, 0), width=3)
        # Body (suit)
        draw.rectangle([262, 600, 762, 1024], fill=(30, 50, 100), outline=(0, 0, 0), width=3)
        # Collar
        draw.polygon([(412, 600), (612, 600), (662, 700), (362, 700)], fill=(255, 255, 255))

        # Add text
        try:
            font = ImageFont.truetype("arial.ttf", 40)
        except:
            font = ImageFont.load_default()

        text = f"{gender.upper()} PROFESSIONAL"
        draw.text((512, 900), text, fill=(255, 255, 255), anchor="mm", font=font)

        img.save(avatar_path)
        print(f"Avatar saved to {avatar_path}")

        # TODO: Integrate with actual AI image generation API
        # Example with OpenAI DALL-E:
        # response = openai.Image.create(prompt=prompt, n=1, size="1024x1024")
        # image_url = response['data'][0]['url']
        # Download and save image

        return avatar_path

    def generate_speech(self, script):
        """
        Convert text script to speech using AI TTS
        """
        print(f"Generating speech from script...")

        audio_path = os.path.join(self.temp_folder, f'speech_{uuid.uuid4().hex[:8]}.mp3')

        # Placeholder: In production, use OpenAI TTS, Google TTS, or ElevenLabs
        # For now, create a silent audio file
        from pydub import AudioSegment
        from pydub.generators import Sine

        # Create a tone as placeholder (in production, use actual TTS)
        duration_ms = len(script) * 100  # Rough estimate: 100ms per character
        tone = Sine(440).to_audio_segment(duration=duration_ms)
        tone.export(audio_path, format="mp3")

        print(f"Speech saved to {audio_path}")

        # TODO: Integrate with actual TTS API
        # Example with OpenAI:
        # response = openai.Audio.create(model="tts-1", voice="alloy", input=script)
        # response.stream_to_file(audio_path)

        return audio_path

    def fetch_and_create_product_scene(self, product_query, logo_path):
        """
        Fetch product from MayerMoover.com and create industrial scene
        """
        print(f"Fetching product from MayerMoover.com: {product_query}")

        try:
            # Search product on MayerMoover.com
            products = self.scraper.search_products(product_query)

            if not products:
                print(f"No products found for: {product_query}")
                return None

            # Use the first product found
            product_data = products[0]
            print(f"Found product: {product_data.get('name', 'Unknown')}")

            # Download product image
            product_img_path = None
            if product_data.get('image_url'):
                product_img_path = os.path.join(
                    self.product_images_folder,
                    f'product_{uuid.uuid4().hex[:8]}.jpg'
                )
                downloaded = self.scraper.download_product_image(
                    product_data['image_url'],
                    product_img_path
                )

                if not downloaded:
                    product_img_path = None

            # Get additional details if URL available
            if product_data.get('url'):
                details = self.scraper.get_product_details(product_data['url'])
                if details:
                    product_data.update(details)

            # Create industrial scene with product
            if not product_img_path:
                # Create placeholder if download failed
                product_img_path = self._create_placeholder_product_image(product_query)

            scene_path = os.path.join(
                self.temp_folder,
                f'scene_{uuid.uuid4().hex[:8]}.png'
            )

            # Generate industrial background scene
            industrial_scene = self.bg_generator.create_industrial_scene(
                product_image_path=product_img_path,
                product_info={
                    'name': product_data.get('name', product_query),
                    'code': product_data.get('code', 'N/A'),
                    'price': product_data.get('price', 'N/A'),
                    'description': product_data.get('description', '')
                },
                size=(1920, 1080)
            )

            # Add MayerMoover logo
            industrial_scene = self.bg_generator.composite_with_logo(
                industrial_scene,
                logo_path,
                position='top-right',
                size=(180, 180)
            )

            # Save scene
            industrial_scene.save(scene_path, 'PNG')
            print(f"Industrial scene created: {scene_path}")

            return {
                'path': scene_path,
                'product_data': product_data
            }

        except Exception as e:
            print(f"Error creating product scene: {e}")
            import traceback
            traceback.print_exc()
            return None

    def _create_placeholder_product_image(self, product_name):
        """
        Create placeholder product image if download fails
        """
        img_path = os.path.join(self.temp_folder, f'placeholder_{uuid.uuid4().hex[:8]}.png')

        img = Image.new('RGB', (800, 600), color=(255, 255, 255))
        draw = ImageDraw.Draw(img)

        draw.rectangle([100, 100, 700, 500], fill=(230, 230, 250), outline=(0, 0, 0), width=5)

        try:
            font = ImageFont.truetype("arial.ttf", 60)
            small_font = ImageFont.truetype("arial.ttf", 30)
        except:
            font = ImageFont.load_default()
            small_font = font

        draw.text((400, 250), "PRODOTTO", fill=(0, 0, 0), anchor="mm", font=font)
        draw.text((400, 350), product_name[:30], fill=(50, 50, 50), anchor="mm", font=small_font)

        img.save(img_path)
        return img_path

    def search_product_images(self, query):
        """
        Search for product images from MayerMoover.com
        """
        try:
            products = self.scraper.search_products(query)
            return products[:5]  # Return top 5 results
        except Exception as e:
            print(f"Error searching products: {e}")
            return []

    def add_logo_overlay(self, frame, logo_path, position='top-right', size=(150, 150)):
        """
        Add logo overlay to video frame
        """
        try:
            # Load logo
            logo = Image.open(logo_path).convert('RGBA')
            logo = logo.resize(size, Image.Resampling.LANCZOS)

            # Convert frame to PIL Image
            frame_pil = Image.fromarray(frame).convert('RGBA')

            # Calculate position
            if position == 'top-right':
                x = frame_pil.width - logo.width - 20
                y = 20
            elif position == 'top-left':
                x = 20
                y = 20
            elif position == 'bottom-right':
                x = frame_pil.width - logo.width - 20
                y = frame_pil.height - logo.height - 20
            elif position == 'bottom-left':
                x = 20
                y = frame_pil.height - logo.height - 20
            else:  # center
                x = (frame_pil.width - logo.width) // 2
                y = (frame_pil.height - logo.height) // 2

            # Paste logo
            frame_pil.paste(logo, (x, y), logo)

            # Convert back to array
            return np.array(frame_pil.convert('RGB'))

        except Exception as e:
            print(f"Error adding logo: {e}")
            return frame

    def compose_video(self, avatar_path, audio_path, product_scenes, logo_path, script):
        """
        Compose final video with avatar, products in industrial scenes, and logo branding
        """
        print("Composing final video...")

        try:
            # Load audio to get duration
            audio = AudioFileClip(audio_path)
            duration = audio.duration

            # Calculate timing
            if product_scenes:
                # Divide video: avatar intro + product scenes
                avatar_duration = duration * 0.2  # 20% for avatar intro
                product_duration_each = (duration * 0.8) / len(product_scenes)
            else:
                avatar_duration = duration
                product_duration_each = 0

            # Create avatar intro clip
            avatar_img = ImageClip(avatar_path).set_duration(avatar_duration)
            avatar_clip = avatar_img.resize(height=1080).set_position('center')

            # Create product scene clips
            clips = [avatar_clip]

            current_time = avatar_duration
            for i, scene_data in enumerate(product_scenes):
                scene_clip = ImageClip(scene_data['path']).set_duration(product_duration_each)
                scene_clip = scene_clip.set_start(current_time)
                clips.append(scene_clip)
                current_time += product_duration_each

            # Composite video (Full HD 1920x1080)
            video = CompositeVideoClip(clips, size=(1920, 1080))

            # Add logo overlay to avatar clip only (product scenes already have logo)
            if os.path.exists(logo_path):
                def add_logo_to_avatar(get_frame, t):
                    frame = get_frame(t)
                    # Only add logo during avatar section
                    if t < avatar_duration:
                        return self.add_logo_overlay(frame, logo_path, position='top-right', size=(150, 150))
                    return frame

                video = video.fl(add_logo_to_avatar)

            # Add audio
            video = video.set_audio(audio)

            # Export video
            output_path = os.path.join(self.output_folder, f'video_{datetime.now().strftime("%Y%m%d_%H%M%S")}.mp4')
            video.write_videofile(
                output_path,
                fps=24,
                codec='libx264',
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a',
                remove_temp=True,
                preset='medium'
            )

            print(f"Video saved to {output_path}")
            return output_path

        except Exception as e:
            print(f"Error composing video: {e}")
            import traceback
            traceback.print_exc()
            raise

    def cleanup_temp_files(self):
        """
        Clean up temporary files
        """
        import shutil
        if os.path.exists(self.temp_folder):
            shutil.rmtree(self.temp_folder)
            os.makedirs(self.temp_folder, exist_ok=True)
