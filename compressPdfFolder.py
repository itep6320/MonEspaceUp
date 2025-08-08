import os
from pdf2image import convert_from_path
from PIL import Image
from pypdf import PdfWriter

# Chemin du dossier contenant les PDF
folder_path = r"C:\Users\ITEP6320\OneDrive - orange.com\_perso\Retraite\Retraite\Facteur 1984"

def compress_pdf_images(input_path, output_path, dpi=100, quality=70):
    """Compresse un fichier PDF en convertissant les pages en images puis en recréant un PDF."""
    
    # Convertir les pages du PDF en images
    images = convert_from_path(input_path, dpi=dpi)

    # Réduire la taille des images et les sauvegarder temporairement
    image_files = []
    for i, img in enumerate(images):
        temp_image_path = f"{output_path}_page_{i}.jpg"
        img = img.convert("RGB")  # Convertir en format RGB
        img.save(temp_image_path, "JPEG", quality=quality)  # Compression JPEG
        image_files.append(temp_image_path)

    # Recréer le PDF avec les images compressées
    writer = PdfWriter()
    for img_path in image_files:
        img = Image.open(img_path)
        writer.add_page_from_image(img)
        os.remove(img_path)  # Supprimer l'image temporaire

    # Sauvegarde du PDF final
    with open(output_path, "wb") as output_file:
        writer.write(output_file)

    print(f"✅ Compression terminée : {output_path}")

def process_all_pdfs(folder):
    """Parcourt le dossier et compresse tous les fichiers PDF."""
    for filename in os.listdir(folder):
        if filename.lower().endswith(".pdf"):
            input_file = os.path.join(folder, filename)
            output_file = os.path.join(folder, filename.replace(".pdf", "_Zip_.pdf"))

            print(f"Compression de : {filename} → {output_file}")
            try:
                compress_pdf_images(input_file, output_file)
            except Exception as e:
                print(f"❌ Erreur lors de la compression de {filename} : {e}")

# Exécuter le script
process_all_pdfs(folder_path)
