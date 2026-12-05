"""Sélection de photographies pour l'accueil."""
from layout import image


def gallery():
    photos = [("hero", "Assortiment"), ("part3", "Mariage"), ("part1", "Famille")]
    slides = []
    buttons = []

    for index, (photo, label) in enumerate(photos):
        first = index == 0
        picture = image(photo, hero=first, sizes="(max-width: 760px) 100vw, (max-width: 1440px) 53vw, 760px")
        slides.append(
            f'<div class="biscuit-slide" id="photo-{photo}"{"" if first else " hidden"}>{picture}</div>'
        )
        buttons.append(
            f'<button type="button" aria-controls="photo-{photo}" '
            f'aria-pressed="{str(first).lower()}">{label}</button>'
        )

    return f'''<div class="biscuit-gallery">
    <div class="biscuit-slides" aria-live="polite" aria-atomic="true">{"".join(slides)}</div>
    <div class="biscuit-choices" role="group" aria-label="Choisir la photographie de sablés" hidden>
      {"".join(buttons)}
    </div></div>'''
