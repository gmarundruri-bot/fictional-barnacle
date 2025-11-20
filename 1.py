import timeit
import requests
import multiprocessing
import os
import sys
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import time
from urllib.parse import urlparse

# Check dependencies
try:
    import requests
except ImportError:
    print("ERROR: Package 'requests' tidak terinstall.")
    print("Jalankan: pip install requests")
    sys.exit(1)

# Create images folder if it doesn't exist
if not os.path.exists('images'):
    os.makedirs('images')
    print("Folder 'images' berhasil dibuat")

# Improved URL list with proper image URLs
def get_image_urls(count=10):
    """Generate proper image URLs from picsum.photos"""
    base_url = "https://picsum.photos/200/300"
    return [f"{base_url}?random={i}" for i in range(count)]

image_urls = get_image_urls(10)
print(f"URLs yang akan didownload: {len(image_urls)} images")

def download_image(image_data):
    """
    Fungsi untuk mendownload satu gambar
    Accepts either URL string or tuple (url, index)
    """
    if isinstance(image_data, tuple):
        image_url, index = image_data
    else:
        image_url = image_data
        index = image_urls.index(image_url) if image_url in image_urls else 0
    
    try:
        print(f"Memulai download [{index}]: {image_url}")
        response = requests.get(image_url, timeout=15, stream=True)
        if response.status_code == 200:
            # Generate unique filename
            parsed_url = urlparse(image_url)
            filename = f"images/image_{index}_{int(time.time())}.jpg"
            
            with open(filename, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            file_size = os.path.getsize(filename) / 1024  # Size in KB
            print(f'✓ Downloaded [{index}]: {filename} ({file_size:.1f} KB)')
            return True
        else:
            print(f'✗ Error [{index}]: {image_url} - Status {response.status_code}')
            return False
    except Exception as e:
        print(f'✗ Exception [{index}]: {image_url} - {e}')
        return False

def normal_execution():
    """Eksekusi sequential"""
    print("\n" + "="*50)
    print("Starting NORMAL execution...")
    print("="*50)
    start = timeit.default_timer()
    
    success_count = 0
    for i, image_url in enumerate(image_urls):
        if download_image((image_url, i)):
            success_count += 1
    
    end = timeit.default_timer()
    execution_time = end - start
    print(f'\nNormal Execution: {success_count}/{len(image_urls)} files downloaded')
    print(f'Normal Execution Time: {execution_time:.2f} seconds')
    return execution_time, success_count

def threading_download(max_workers=5):
    """Eksekusi menggunakan multithreading"""
    print("\n" + "="*50)
    print("Starting THREADING execution...")
    print("="*50)
    start = timeit.default_timer()
    
    success_count = 0
    # Create list of (url, index) tuples
    image_data = [(url, i) for i, url in enumerate(image_urls)]
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(download_image, image_data))
        success_count = sum(results)
    
    end = timeit.default_timer()
    execution_time = end - start
    print(f'\nThreading Execution: {success_count}/{len(image_urls)} files downloaded')
    print(f'Threading Execution Time: {execution_time:.2f} seconds')
    return execution_time, success_count

def multiprocessing_download(max_workers=3):
    """Eksekusi menggunakan multiprocessing"""
    print("\n" + "="*50)
    print("Starting MULTIPROCESSING execution...")
    print("="*50)
    start = timeit.default_timer()
    
    success_count = 0
    # Create list of (url, index) tuples
    image_data = [(url, i) for i, url in enumerate(image_urls)]
    
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(download_image, image_data))
        success_count = sum(results)
    
    end = timeit.default_timer()
    execution_time = end - start
    print(f'\nMultiprocessing Execution: {success_count}/{len(image_urls)} files downloaded')
    print(f'Multiprocessing Execution Time: {execution_time:.2f} seconds')
    return execution_time, success_count

def cleanup_images():
    """Clean up downloaded images between runs"""
    for file in os.listdir('images'):
        if file.endswith('.jpg'):
            os.remove(os.path.join('images', file))
    print("Cleaned up existing images")

def performance_analysis(execution_results):
    """Analyze and display performance results"""
    print("\n" + "=" * 60)
    print("PERFORMANCE ANALYSIS")
    print("=" * 60)
    
    print(f"{'METHOD':<20} {'TIME (s)':<12} {'SUCCESS':<10} {'SPEEDUP':<10}")
    print("-" * 60)
    
    normal_time, normal_success = execution_results['NORMAL']
    
    for method, (time_taken, success_count) in execution_results.items():
        if method == 'NORMAL':
            speedup = 1.0
        else:
            speedup = execution_results['NORMAL'][0] / time_taken if time_taken > 0 else 0
        
        print(f"{method:<20} {time_taken:<12.2f} {success_count:<10} {speedup:<10.2f}x")
    
    # Find fastest method (excluding failed downloads)
    successful_methods = {k: v for k, v in execution_results.items() if v[1] > 0}
    if successful_methods:
        fastest = min(successful_methods.items(), key=lambda x: x[1][0])
        print(f"\n🏆 Fastest method: {fastest[0]} ({fastest[1][0]:.2f}s)")
        
        if normal_time > 0 and fastest[1][0] > 0:
            overall_speedup = normal_time / fastest[1][0]
            print(f"🚀 Performance improvement: {overall_speedup:.2f}x faster than sequential")

if __name__ == "__main__":
    print("=" * 60)
    print("GROUP ASSIGNMENT: MULTIPROCESSING vs MULTITHREADING")
    print("=" * 60)
    print(f"Total images to download: {len(image_urls)}")
    print("-" * 60)
    
    execution_results = {}
    
    try:
        # Test internet connection first
        print("Testing koneksi internet...")
        test_response = requests.get("https://picsum.photos/100", timeout=10)
        if test_response.status_code == 200:
            print("✓ Koneksi internet OK")
        else:
            print("✗ Masalah dengan koneksi internet atau website")
            sys.exit(1)
        
        # Clean up before starting
        cleanup_images()
        
        # Run sequential method first
        execution_results['NORMAL'] = normal_execution()
        time.sleep(1)
        
        # Run threading
        execution_results['THREADING'] = threading_download(max_workers=5)
        time.sleep(1)
        
        # Run multiprocessing
        execution_results['MULTIPROCESSING'] = multiprocessing_download(max_workers=3)
        
        # Performance analysis
        performance_analysis(execution_results)
        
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