import sys
import time
import subprocess

import requests
import selenium
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
chrome_options = Options()
chrome_options.add_argument("--window-size=1920,1080")  # set window size to native GUI size
chrome_options.add_argument("--disable-extensions")
# chrome_options.add_argument("--disable-gpu")
# chrome_options.add_argument("--headless")

import undetected_chromedriver as uc

scroll_counter = 0

def get_video_url():
    try:
        video = driver.find_element(By.XPATH, '//video')
        video_url = video.get_attribute('src')
        if video_url:
            print(f"Video URL found: {video_url}")
            return video_url
        else:
            video_source = video.find_elements(By.XPATH, '//source')[0]
            print(f"Video source found: {video_source.get_attribute('src')}")
            return video_source.get_attribute('src')
    except Exception as e:
        print(f"Error getting video URL: {e}")
        return None

def download_file():
    try:
        video_url = get_video_url()
        if video_url and not video_url.startswith('blob'):
            print(f"Downloading video from: {video_url}")
            cookies = driver.get_cookies()
            cookie_header = {cookie['name']: cookie['value'] for cookie in cookies}
            headers = {
                'User-Agent': driver.execute_script("return navigator.userAgent;"),
                'Referer': driver.current_url,
                'Cookie': '; '.join([f"{name}={value}" for name, value in cookie_header.items()])
            }
            request = requests.get(video_url, stream=True, headers=headers)
            if request.status_code == 200:
                with open('video.mp4', 'wb') as file:
                    for chunk in request.iter_content(chunk_size=8192):
                        file.write(chunk)
                print("Video downloaded successfully.")

        else:
            print("No video URL found to download., Skipping")
    except Exception as e:
        print(f"Error downloading file: {e}")

def scroll_down():
    try:
        driver.execute_script("""document.getElementById("column-list-container").scrollBy({
            top: 1
        });""")
        print("Scrolled down the page.")
    except Exception as e:
        print(f"Error scrolling down: {e}")

def get_data_about_video(index: int):
    try:
        article_element = driver.find_element(By.XPATH, f'//article[@data-scroll-index={index}]')
        likes_count = article_element.find_element(By.XPATH, '//strong[contains(@data-e2e, "like-count")]').text
        comments_count = article_element.find_element(By.XPATH, '//strong[contains(@data-e2e, "comment-count")]').text
        shares_count = article_element.find_element(By.XPATH, '//strong[contains(@data-e2e, "share-count")]').text
        print(f"Likes: {likes_count}, Comments: {comments_count}, Shares: {shares_count}")
        return {
            'likes': likes_count,
            'comments': comments_count,
            'shares': shares_count
        }
    except Exception as e:
        print(f"Error getting video data: {e}")

print(uc.find_chrome_executable())
driver = uc.Chrome(options=chrome_options, debug=True)

driver.maximize_window()
driver.switch_to.window(driver.current_window_handle)
driver.implicitly_wait(5)

driver.get('https://tiktok.com')
time.sleep(2)
driver.get('https://tiktok.com')

try:
    driver.find_element(By.XPATH, '//div[@data-e2e="modal-close-inner-button"]').click()
except:
    pass

time.sleep(3)

driver.maximize_window()
time.sleep(1)
feed_window = driver.find_element(By.XPATH, '//div[@id="column-list-container"]')
while True:
    try:
        download_file(),
        time.sleep(2)
        get_data_about_video(scroll_counter)
        scroll_down()
        scroll_counter += 1
        time.sleep(2)
    except Exception as e:
        print(f"Error during download or scrolling: {e}")




