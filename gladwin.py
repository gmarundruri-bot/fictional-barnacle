import timeit
import requests
import threading
import multiprocessing
import os
import sys
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# Cek dependencies
try:
    import requests
except ImportError:
    print("ERROR: Package 'requests' tidak terinstall.")
    print("Jalankan: pip install requests")
    sys.exit(1)

# Membuat folder images jika belum ada
if not os.path.exists('images'):
    os.makedirs('images')
    print("Folder 'images' berhasil dibuat")

# Reduce number of images for testing
image_urls = []
for i in range(100, 110):  # Hanya 10 gambar untuk testing awal
    image_urls.append(f'https://picsum.photos/{i}')

print(f"URLs yang akan didownload: {image_urls}")

def download_image(image_url):
    """Fungsi untuk mendownload satu gambar"""
    try:
        print(f"Memulai download: {image_url}")
        response = requests.get(image_url, timeout=10)
        if response.status_code == 200:
            filename = f"images/{image_url.split('/')[-1]}.jpg"
            with open(filename, 'wb') as f:
                f.write(response.content)
            print(f'✓ Downloaded: {filename}')
            return True
        else:
            print(f'✗ Error: {image_url} - Status {response.status_code}')
            return False
    except Exception as e:
        print(f'✗ Exception: {image_url} - {e}')
        return False

def normal_execution():
    """Eksekusi sequential"""
    print("\n" + "="*50)
    print("Starting NORMAL execution...")
    print("="*50)
    start = timeit.default_timer()
    
    success_count = 0
    for image_url in image_urls:
        if download_image(image_url):
            success_count += 1
    
    end = timeit.default_timer()
    execution_time = end - start
    print(f'\nNormal Execution: {success_count}/{len(image_urls)} files downloaded')
    print(f'Normal Execution Time: {execution_time:.2f} seconds')
    return execution_time

def threading_download():
    """Eksekusi menggunakan multithreading"""
    print("\n" + "="*50)
    print("Starting THREADING execution...")
    print("="*50)
    start = timeit.default_timer()
    
    success_count = 0
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(download_image, image_urls))
        success_count = sum(results)
    
    end = timeit.default_timer()
    execution_time = end - start
    print(f'\nThreading Execution: {success_count}/{len(image_urls)} files downloaded')
    print(f'Threading Execution Time: {execution_time:.2f} seconds')
    return execution_time

def multiprocessing_download():
    """Eksekusi menggunakan multiprocessing"""
    print("\n" + "="*50)
    print("Starting MULTIPROCESSING execution...")
    print("="*50)
    start = timeit.default_timer()
    
    success_count = 0
    with ProcessPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(download_image, image_urls))
        success_count = sum(results)
    
    end = timeit.default_timer()
    execution_time = end - start
    print(f'\nMultiprocessing Execution: {success_count}/{len(image_urls)} files downloaded')
    print(f'Multiprocessing Execution Time: {execution_time:.2f} seconds')
    return execution_time

if __name__ == "__main__":
    print("=" * 60)
    print("GROUP ASSIGNMENT: MULTIPROCESSING vs MULTITHREADING")
    print("=" * 60)
    print(f"Total images to download: {len(image_urls)}")
    print("Testing dengan 10 gambar terlebih dahulu...")
    print("-" * 60)
    
    execution_times = {}
    
    try:
        # Test koneksi internet terlebih dahulu
        print("Testing koneksi internet...")
        test_response = requests.get("https://picsum.photos/100", timeout=5)
        if test_response.status_code == 200:
            print("✓ Koneksi internet OK")
        else:
            print("✗ Masalah dengan koneksi internet atau website")
        
        # Jalankan metode sequential dulu
        execution_times['NORMAL'] = normal_execution()
        
        # Tunggu sedikit sebelum metode berikutnya
        import time
        time.sleep(2)
        
        # Jalankan threading
        execution_times['THREADING'] = threading_download()
        
        # Tunggu sedikit sebelum metode berikutnya
        time.sleep(2)
        
        # Jalankan multiprocessing
        execution_times['MULTIPROCESSING'] = multiprocessing_download()
        
        # Performance comparison
        print("\n" + "=" * 50)
        print("PERFORMANCE SUMMARY")
        print("=" * 50)
        for method, time in execution_times.items():
            print(f"{method:<15}: {time:>7.2f} seconds")
        
        fastest = min(execution_times, key=execution_times.get)
        if execution_times['NORMAL'] > 0:
            speedup = execution_times['NORMAL'] / execution_times[fastest]
            print(f"\nFastest method: {fastest} ({speedup:.2f}x faster than sequential)")
        else:
            print(f"\nFastest method: {fastest}")
        
    except KeyboardInterrupt:
        print("\nProgram dihentikan oleh user (Ctrl+C)")
    except requests.ConnectionError:
        print("\nERROR: Tidak ada koneksi internet")
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
    
    print("\nProgram selesai!")
    print("Cek folder 'images' untuk file yang berhasil didownload")