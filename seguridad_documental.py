from pathlib import Path
from docx import Document
from pypdf import PdfReader, PdfWriter

def limpiar_metadatos_docx(ruta_entrada, ruta_salida):
    doc = Document(ruta_entrada)
    props = doc.core_properties
    
    # Eliminar metadatos sensibles de autoría y trazabilidad interna
    props.author = ""
    props.last_modified_by = ""
    props.title = "Documento Confidencial"
    props.subject = ""
    props.keywords = ""
    props.comments = ""
    props.category = ""
    props.company = ""
    
    doc.save(ruta_salida)
    print(f"🧹 Metadatos Word eliminados -> {ruta_salida.name}")

def limpiar_y_cifrar_pdf(ruta_entrada, ruta_salida, password=None):
    lector = PdfReader(ruta_entrada)
    escritor = PdfWriter()

    for pagina in lector.pages:
        escritor.add_page(pagina)

    # Borrar metadatos ocultos del PDF (/Author, /Creator, /Producer, etc.)
    escritor.add_metadata({
        "/Title": "Documento Protegido",
        "/Author": "",
        "/Subject": "",
        "/Creator": "",
        "/Producer": ""
    })

    # Cifrar el PDF con contraseña si se especifica (AES-256)
    if password:
        escritor.encrypt(user_password=password, owner_password=password, algorithm="AES-256")
        estado_cifrado = "Cifrado con contraseña (AES-256)"
    else:
        estado_cifrado = "Sin contraseña (solo limpieza de metadatos)"

    with open(ruta_salida, "wb") as f_out:
        escritor.write(f_out)

    print(f"🔒 PDF procesado ({estado_cifrado}) -> {ruta_salida.name}")

if __name__ == "__main__":
    carpeta = Path(__file__).parent
    
    # 1. Demostración con Word (.docx)
    demo_docx = carpeta / "borrador_interno.docx"
    if not demo_docx.exists():
        doc = Document()
        doc.core_properties.author = "Abogado Senior - Despacho Interno"
        doc.core_properties.comments = "OJO: No bajar de 50.000 EUR en la negociación"
        doc.add_heading("CONTRATO DE PRESTACIÓN DE SERVICIOS", level=1)
        doc.add_paragraph("Cláusula Primera. Objeto del contrato...")
        doc.save(demo_docx)

    limpiar_metadatos_docx(demo_docx, carpeta / "LIMPIO_borrador_externo.docx")

    # 2. Demostración con PDF (.pdf) si existe algún PDF en la carpeta
    pdfs_encontrados = [p for p in carpeta.glob("*.pdf") if not p.name.startswith("SEGURO_")]
    for pdf_in in pdfs_encontrados:
        pdf_out = carpeta / f"SEGURO_{pdf_in.name}"
        limpiar_y_cifrar_pdf(pdf_in, pdf_out, password="ClaveSegura2026!")

    print("\n✅ Auditoría y limpieza de seguridad documental completada.")
