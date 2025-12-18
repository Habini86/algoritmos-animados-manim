import os
import shutil

base_dir = os.path.join("media", "videos")
dest_dir = os.path.join(base_dir, "all")

os.makedirs(dest_dir, exist_ok=True)

for root, dirs, files in os.walk(base_dir):
    # Ignora a pasta 'all' e 'partial_movie_files'
    if root == dest_dir or "partial_movie_files" in root:
        continue
    for file in files:
        if file.endswith((".mp4", ".webm", ".mov")):
            src_path = os.path.join(root, file)
            dst_path = os.path.join(dest_dir, file)
            # Evita sobrescrever arquivos com o mesmo nome
            if os.path.exists(dst_path):
                base, ext = os.path.splitext(file)
                i = 1
                while os.path.exists(os.path.join(dest_dir, f"{base}_{i}{ext}")):
                    i += 1
                dst_path = os.path.join(dest_dir, f"{base}_{i}{ext}")
            shutil.move(src_path, dst_path)
            print(f"Movido: {src_path} -> {dst_path}")