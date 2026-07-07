from PIL import Image
import os
import subprocess

tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

carpeta = input("Ingresa ruta: ").strip()

if not os.path.exists(carpeta):
    print(f"❌ Carpeta no existe")
    exit()

print(f"\n📁 Procesando: {carpeta}\n")

textos = []

for archivo in sorted(os.listdir(carpeta)):
    if archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
        ruta = os.path.join(carpeta, archivo)
        
        try:
            print(f'{archivo}...', end=' ')
            
            temp_output = os.path.join(carpeta, 'temp_ocr')
            
            result = subprocess.run(
                [tesseract_path, ruta, temp_output, '-l', 'spa'],
                capture_output=True,
                text=True,
                timeout=60
            )
            
            temp_file = temp_output + '.txt'
            if os.path.exists(temp_file):
                with open(temp_file, 'r', encoding='utf-8') as f:
                    texto = f.read().strip()
                if texto:
                    textos.append(texto)
                os.remove(temp_file)
            
            print('✓')
        except Exception as e:
            print(f'✗ {e}')

ruta_salida = os.path.join(carpeta, 'resultado.txt')
with open(ruta_salida, 'w', encoding='utf-8') as f:
    f.write('\n\n'.join(textos))

print(f'\n✅ Archivo guardado: {ruta_salida}')