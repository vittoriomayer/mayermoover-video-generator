from PIL import Image, ImageDraw, ImageFilter, ImageFont
import random
import os

class IndustrialBackgroundGenerator:
    """
    Genera sfondi industriali realistici per ambientare i prodotti
    """

    def __init__(self):
        self.backgrounds_folder = 'backgrounds'
        os.makedirs(self.backgrounds_folder, exist_ok=True)

    def create_industrial_scene(self, product_image_path, product_info, size=(1920, 1080)):
        """
        Crea una scena industriale con il prodotto e le sue informazioni
        """
        # Crea sfondo industriale
        background = self._generate_industrial_background(size)

        # Carica immagine prodotto
        try:
            product_img = Image.open(product_image_path).convert('RGBA')
        except:
            product_img = self._create_placeholder_product(size[0]//3, size[1]//3)

        # Ridimensiona prodotto mantenendo proporzioni
        max_product_width = size[0] // 2
        max_product_height = int(size[1] * 0.6)

        product_img.thumbnail((max_product_width, max_product_height), Image.Resampling.LANCZOS)

        # Posiziona prodotto al centro-sinistra
        product_x = size[0] // 4 - product_img.width // 2
        product_y = size[1] // 2 - product_img.height // 2

        # Aggiungi ombra al prodotto
        shadow = self._create_shadow(product_img.size)
        background.paste(shadow, (product_x + 20, product_y + 20), shadow)

        # Incolla prodotto
        background.paste(product_img, (product_x, product_y), product_img)

        # Aggiungi pannello informazioni a destra
        info_panel = self._create_info_panel(product_info, width=size[0]//2, height=size[1])
        background.paste(info_panel, (size[0]//2, 0), info_panel)

        return background

    def _generate_industrial_background(self, size):
        """
        Genera uno sfondo che simula un ambiente industriale
        """
        width, height = size

        # Base: gradiente metallico
        img = Image.new('RGB', size, color=(50, 55, 60))
        draw = ImageDraw.Draw(img)

        # Gradiente verticale
        for y in range(height):
            darkness = int(50 + (y / height) * 30)
            color = (darkness, darkness + 5, darkness + 10)
            draw.line([(0, y), (width, y)], fill=color)

        # Aggiungi texture industriale
        img = self._add_industrial_texture(img)

        # Aggiungi elementi industriali
        img = self._add_industrial_elements(img)

        return img

    def _add_industrial_texture(self, img):
        """
        Aggiungi texture metallica/industriale
        """
        width, height = img.size
        pixels = img.load()

        # Aggiungi noise per texture metallica
        import random
        for _ in range(width * height // 100):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            current = pixels[x, y]
            variation = random.randint(-10, 10)
            pixels[x, y] = tuple(max(0, min(255, c + variation)) for c in current)

        # Applica leggero blur per smoothing
        img = img.filter(ImageFilter.GaussianBlur(radius=0.5))

        return img

    def _add_industrial_elements(self, img):
        """
        Aggiungi elementi grafici industriali (griglie, linee, etc.)
        """
        draw = ImageDraw.Draw(img, 'RGBA')
        width, height = img.size

        # Linee orizzontali sottili
        line_color = (100, 110, 120, 100)
        for i in range(0, height, height // 10):
            draw.line([(0, i), (width, i)], fill=line_color, width=1)

        # Angoli decorativi
        corner_color = (150, 160, 170, 150)
        corner_length = 50

        # Top-left
        draw.line([(0, 0), (corner_length, 0)], fill=corner_color, width=3)
        draw.line([(0, 0), (0, corner_length)], fill=corner_color, width=3)

        # Top-right
        draw.line([(width - corner_length, 0), (width, 0)], fill=corner_color, width=3)
        draw.line([(width, 0), (width, corner_length)], fill=corner_color, width=3)

        # Bottom-left
        draw.line([(0, height - corner_length), (0, height)], fill=corner_color, width=3)
        draw.line([(0, height), (corner_length, height)], fill=corner_color, width=3)

        # Bottom-right
        draw.line([(width - corner_length, height), (width, height)], fill=corner_color, width=3)
        draw.line([(width, height - corner_length), (width, height)], fill=corner_color, width=3)

        return img

    def _create_shadow(self, size):
        """
        Crea un'ombra per il prodotto
        """
        shadow = Image.new('RGBA', size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(shadow)

        # Ombra ellittica sotto il prodotto
        shadow_color = (0, 0, 0, 80)
        ellipse_bbox = [
            size[0] * 0.1,
            size[1] * 0.8,
            size[0] * 0.9,
            size[1] * 0.95
        ]
        draw.ellipse(ellipse_bbox, fill=shadow_color)

        # Blur per rendere l'ombra più naturale
        shadow = shadow.filter(ImageFilter.GaussianBlur(radius=15))

        return shadow

    def _create_info_panel(self, product_info, width, height):
        """
        Crea pannello informativo con codice e prezzo
        """
        panel = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(panel)

        # Sfondo semi-trasparente per il pannello
        panel_bg = Image.new('RGBA', (width - 100, height - 200), (40, 45, 50, 220))
        panel_bg_blur = panel_bg.filter(ImageFilter.GaussianBlur(radius=2))
        panel.paste(panel_bg_blur, (50, 100))

        # Bordo pannello
        draw.rectangle([50, 100, width - 50, height - 100], outline=(150, 160, 170, 255), width=3)

        # Testo informazioni prodotto
        try:
            title_font = ImageFont.truetype("arial.ttf", 60)
            info_font = ImageFont.truetype("arial.ttf", 45)
            label_font = ImageFont.truetype("arial.ttf", 35)
        except:
            title_font = ImageFont.load_default()
            info_font = title_font
            label_font = title_font

        y_position = 180

        # Nome prodotto
        name = product_info.get('name', 'PRODOTTO')
        # Wrap text if too long
        if len(name) > 30:
            name = name[:27] + '...'

        draw.text((width // 2, y_position), name, fill=(255, 255, 255), anchor="mm", font=title_font)

        y_position += 120

        # Codice prodotto
        if product_info.get('code'):
            draw.text((150, y_position), "CODICE:", fill=(180, 190, 200), anchor="lm", font=label_font)
            draw.text((150, y_position + 60), product_info['code'], fill=(255, 255, 255), anchor="lm", font=info_font)
            y_position += 180

        # Prezzo
        if product_info.get('price'):
            draw.text((150, y_position), "PREZZO:", fill=(180, 190, 200), anchor="lm", font=label_font)
            price_text = f"€ {product_info['price']}" if '€' not in product_info['price'] else product_info['price']
            draw.text((150, y_position + 60), price_text, fill=(100, 255, 100), anchor="lm", font=info_font)
            y_position += 180

        # Descrizione (se disponibile)
        if product_info.get('description'):
            description = product_info['description'][:150]
            if len(product_info['description']) > 150:
                description += '...'

            # Word wrap per descrizione
            words = description.split()
            lines = []
            current_line = []

            for word in words:
                current_line.append(word)
                test_line = ' '.join(current_line)
                if len(test_line) > 35:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]

            if current_line:
                lines.append(' '.join(current_line))

            draw.text((150, y_position), "DESCRIZIONE:", fill=(180, 190, 200), anchor="lm", font=label_font)
            y_position += 60

            for line in lines[:4]:  # Max 4 righe
                draw.text((150, y_position), line, fill=(220, 220, 220), anchor="lm", font=label_font)
                y_position += 50

        return panel

    def _create_placeholder_product(self, width, height):
        """
        Crea un placeholder per prodotto se l'immagine non è disponibile
        """
        img = Image.new('RGBA', (width, height), (200, 200, 200, 255))
        draw = ImageDraw.Draw(img)

        # Disegna un box prodotto generico
        draw.rectangle([20, 20, width - 20, height - 20], fill=(150, 150, 150), outline=(100, 100, 100), width=3)

        try:
            font = ImageFont.truetype("arial.ttf", 40)
        except:
            font = ImageFont.load_default()

        draw.text((width // 2, height // 2), "PRODOTTO", fill=(255, 255, 255), anchor="mm", font=font)

        return img

    def composite_with_logo(self, scene, logo_path, position='top-right', size=(150, 150)):
        """
        Aggiungi logo MayerMoover sulla scena
        """
        try:
            logo = Image.open(logo_path).convert('RGBA')
            logo = logo.resize(size, Image.Resampling.LANCZOS)

            # Calcola posizione
            if position == 'top-right':
                x = scene.width - logo.width - 30
                y = 30
            elif position == 'top-left':
                x = 30
                y = 30
            elif position == 'bottom-right':
                x = scene.width - logo.width - 30
                y = scene.height - logo.height - 30
            elif position == 'bottom-left':
                x = 30
                y = scene.height - logo.height - 30
            else:
                x = (scene.width - logo.width) // 2
                y = 30

            # Aggiungi sfondo bianco semi-trasparente dietro il logo
            logo_bg = Image.new('RGBA', (logo.width + 20, logo.height + 20), (255, 255, 255, 200))
            scene.paste(logo_bg, (x - 10, y - 10), logo_bg)

            # Incolla logo
            scene.paste(logo, (x, y), logo)

        except Exception as e:
            print(f"Error adding logo: {e}")

        return scene
